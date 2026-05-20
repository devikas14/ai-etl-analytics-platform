from sqlalchemy.orm import Session

from app.models.ingestion import PipelineRun


def create_pipeline_run(
    db: Session,
    filename: str,
    status: str
):

    pipeline = PipelineRun(
        filename=filename,
        status=status
    )

    db.add(pipeline)

    db.commit()

    db.refresh(pipeline)

    return pipeline


def update_pipeline_run(
    db: Session,
    pipeline_id: int,
    status: str,
    total_rows: int,
    cleaned_rows: int,
    schema_info: str
):

    pipeline = db.query(PipelineRun).filter(
        PipelineRun.id == pipeline_id
    ).first()

    pipeline.status = status

    pipeline.total_rows = total_rows

    pipeline.cleaned_rows = cleaned_rows

    pipeline.schema_info = schema_info

    db.commit()

    db.refresh(pipeline)

    return pipeline