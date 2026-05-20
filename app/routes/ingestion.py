from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
import shutil
import os
import json

from app.database import get_db
from app.models.ingestion import PipelineRun
from app.services.parser_service import parse_file
from app.services.loader_service import load_to_database

from app.services.db_service import (
    create_pipeline_run,
    update_pipeline_run
)

router = APIRouter()
UPLOAD_DIR = "app/uploads"

@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    #Create pipeline entry in the database
    pipeline = create_pipeline_run(
        db = db,
        filename = file.filename,
        status= "processing"
    )

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    parsed_data = parse_file(file_path)
    cleaned_df = parsed_data["dataframe"]

    table_name = file.filename.split(".")[0].lower()
    load_result = load_to_database(
        cleaned_df,
        table_name
    )

    #Update pipeline entry in the database with the parsed data and mark it as completed
    update_pipeline_run(
        db = db,
        pipeline_id = pipeline.id,
        status = "completed",
        total_rows = parsed_data["original_rows"],
        cleaned_rows = parsed_data["cleaned_rows"],
        schema_info = json.dumps(
            parsed_data["schema"]
        )
    )

    return {

        "pipeline_id": pipeline.id,
        "filename": file.filename,
        "database_table": load_result["table_name"],
        "rows_loaded": load_result["rows_loaded"],
        "data": {
            "columns": parsed_data["columns"],
            "rows": parsed_data["rows"],
            "schema": parsed_data["schema"],
            "preview": parsed_data["preview"]
        }
    }

@router.get("/pipelines")
def get_pipelines(
    db: Session = Depends(get_db)):
    
    pipelines = db.query(
        PipelineRun
    ).all()

    return pipelines