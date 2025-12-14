import polars as pl                                      
from pyiceberg.table import Table                        

def write_polars(table: Table, df: pl.DataFrame):       
    arrow = df.to_arrow()                                
    table.append(arrow)                                  

def read_polars(table: Table) -> pl.DataFrame:           
    scan = table.scan()                                  
    arrow = scan.to_arrow()                              
    return pl.from_arrow(arrow)                          
