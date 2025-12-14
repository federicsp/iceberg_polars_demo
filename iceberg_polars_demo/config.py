from pyiceberg.catalog.sql import SqlCatalog
from pathlib import Path

DB_PATH = Path("iceberg_data/iceberg_catalog.db")
WAREHOUSE = Path("iceberg_data")
DB_PATH.parent.mkdir(parents=True, exist_ok=True)
WAREHOUSE.mkdir(parents=True, exist_ok=True)

def get_catalog():
    return SqlCatalog(
        name="local_sql_catalog",
        uri=f"sqlite:///{DB_PATH.resolve()}",
        warehouse=str(WAREHOUSE),
        properties={}
    )
