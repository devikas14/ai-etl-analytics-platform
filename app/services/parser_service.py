import pandas as pd
import os
from app.services.cleaning_service import clean_dataframe
from app.services.schema_service import detect_schema

def parse_file(file_path: str):

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".csv":
        df = pd.read_csv(file_path)

    elif extension in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)

    elif extension == ".json":
        df = pd.read_json(file_path)

    else:
        return {
            "error": f"Unsupported file format: {extension}"
        }

    #Dectect schema
    schema = detect_schema(df)

    #Clean Dataframe
    cleaned_data = clean_dataframe(df)
    cleaned_df = cleaned_data["dataframe"]

    # Simple transformations
    df.columns = [
        col.lower().replace(" ", "_")
        for col in df.columns
    ]

    # Simple insights
    insights = [
        f"Total rows: {len(df)}",
        f"Total columns: {len(df.columns)}"
    ]

    return {
        "insights": insights,
        "dataframe": cleaned_df,
        "columns": list(cleaned_df.columns),
        "rows": len(cleaned_df),
        "schema": schema,
        "original_rows": cleaned_data["original_rows"],
        "cleaned_rows": cleaned_data["cleaned_rows"],
        "preview": df.head(5).to_dict(orient="records")
    }