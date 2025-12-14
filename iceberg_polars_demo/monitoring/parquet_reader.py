import os
import polars as pl

folder = "iceberg_data/demo/users/data"   
dfs = []                                   

for filename in os.listdir(folder):        
    if filename.endswith(".parquet"):      
        file_path = os.path.join(folder, filename)  
        df = pl.read_parquet(file_path)    
        dfs.append(df)                     


full_df = pl.concat(dfs)
print(full_df)                             
