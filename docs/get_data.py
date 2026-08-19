from sqlalchemy import create_engine
import pandas as pd
from dataclasses import dataclass


@dataclass
class get_data:
    name: str












def get_data(database):
    engine = create_engine(
        "postgresql+psycopg2://postgres:postgres@localhost:5432/MarchMachineLearningMania2026"
        )
    df = pd.read_sql(
        f"SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';",
        engine
)   
    print(df)




