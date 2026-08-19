from pandas import pd
from sqlalchemy import create_engine
from pathlib import Path

# Connection
DATABASE_URL = (
    "postgresql+psycopg://"
    "postgres:postgres@localhost:5432/MarchMachineLearningMania2026"
)

try:
    engine = create_engine(DATABASE_URL)

    with engine.connect() as conn:
        print("PostgreSQL Connected !")
except Exception as e:
    print(f"Error: {e}")



# Find CSVs
DATA_DIR = Path("data/raw/march-machine-learning-mania-2026")

files = list(DATA_DIR.glob("*.csv"))

# Send to PostgreSQL
for file in files:
    print(file)
    table_name = file.stem

    df = pd.read_csv(file)

    df.to_sql(
        table_name, 
        engine,
        if_exists="append",
        index= False
    )






"""
# CAMADA 1: CONEXÃO
print("🔌 Conectando ao PostgreSQL...")
try:
    engine = create_engine("postgresql://postgres:postgres@localhost:5432/MarchMachineLearningMania2026")
    # Testa conexão
    with engine.connect() as conn:
        print("✓ Conexão estabelecida!")
except Exception as e:
    print(f"❌ ERRO de conexão: {e}")
    sys.exit(1)

# CAMADA 2 + 3: DESCOBERTA + CARREGAMENTO
csv_path = Path("data/raw/march-machine-learning-mania-2026")

if not csv_path.exists():
    print(f"❌ Pasta não encontrada: {csv_path}")
    sys.exit(1)

csv_files = list(csv_path.glob("*.csv"))
print(f"📁 Encontrados {len(csv_files)} arquivos CSV\n")

contador = 0
for csv_file in sorted(csv_files):
    table_name = csv_file.stem.lower()
    contador += 1

    try:
        print(f"[{contador}/{len(csv_files)}] Carregando {csv_file.name}...", end=" ")
        df = pd.read_csv(csv_file)
        linhas = len(df)
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"✓ OK ({linhas} linhas)")
    except Exception as e:
        print(f"❌ ERRO: {e}")

print(f"\n✓ Tudo concluído! {contador} tabelas carregadas no PostgreSQL")"""
