from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

# CAMADA 1: CONEXÃO
print("Conectando ao PostgreSQL...")
engine = create_engine("postgresql://postgres:postgres@localhost:5432/MarchMachineLearningMania2026")

# CAMADA 2 + 3: DESCOBERTA + CARREGAMENTO
csv_path = Path("data/raw/march-machine-learning-mania-2026")

for csv_file in sorted(csv_path.glob("*.csv")):
    table_name = csv_file.stem.lower()
    
    print(f"Carregando {csv_file.name} → tabela '{table_name}'...")
    df = pd.read_csv(csv_file)
    df.to_sql(table_name, engine, if_exists='replace', index=False)

print("✓ Tudo carregado!")