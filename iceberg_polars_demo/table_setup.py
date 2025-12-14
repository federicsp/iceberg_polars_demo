from pyiceberg.schema import Schema, NestedField
from pyiceberg.types import LongType, StringType        
from pyiceberg.table import Table                       
from config import get_catalog                          

NAMESPACE = "demo"                                      
TABLE_NAME = "users"                                   
IDENTIFIER = f"{NAMESPACE}.{TABLE_NAME}"               

def setup_table() -> Table:                             
    catalog = get_catalog()                             
    if not catalog._namespace_exists(NAMESPACE):         
        catalog.create_namespace(NAMESPACE)             
    schema = Schema(                                    
        NestedField(1, "id", LongType()),
        NestedField(2, "name", StringType()),    
    )
    if not catalog.table_exists(IDENTIFIER):            
        return catalog.create_table(                    
            identifier=IDENTIFIER,                      
            schema=schema                               
        )
    return catalog.load_table(IDENTIFIER)               
