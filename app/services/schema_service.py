import pandas as pd

def detect_schema(df: pd.DataFrame):
    schema = {}

    for column in df.columns:
        dtype = str(df[column].dtype)
        
        if "int" in dtype:
            detected_type = "integer"
            
        elif "float" in dtype:
            detected_type = "float"

        elif "datetime" in dtype:
            detected_type = "datetime"

        else:
            detected_type = "text"

        schema[column] = detected_type

    return schema
    