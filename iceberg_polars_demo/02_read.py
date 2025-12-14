from table_setup import setup_table                     
from utils_io import read_polars                        

table = setup_table()                                   
df = read_polars(table)                                 

print(df)                                               
