import pandas as pd

from sqlalchemy import create_engine

from app.database import DATABASE_URL


engine = create_engine(DATABASE_URL)


def load_to_database(
    df: pd.DataFrame,
    table_name: str
):

    df.to_sql(
        table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    return {
        "table_name": table_name,
        "rows_loaded": len(df)
    }