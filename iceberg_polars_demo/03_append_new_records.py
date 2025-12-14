import polars as pl                                      
from table_setup import setup_table                     
from utils_io import write_polars                       

table = setup_table()                                   

df = pl.DataFrame({                                     
    "id": [4, 5],                                       
    "name": ["Diana", "Eve"],                           
})

write_polars(table, df)                                 
