import pandas as pd

def clean_dataframe(df: pd.DataFrame):
    
    original_rows = len(df)

    #remove duplicate rows
    df.drop_duplicates()
    
    #Standardize column names
    df.columns = [
        col.strip().lower().replace(" ", "_")
        for col in df.columns
    ]
    
    #fill missing values
    for column in df.columns:
        if df[column].dtype == "object":
            df[column] = df[column].fillna("unknown")

        else:
            df[column] = df[column].fillna(0)

    cleaned_rows = len(df)

    return {
        "dataframe": df,
        "original_rows": original_rows,
        "cleaned_rows": cleaned_rows
    }