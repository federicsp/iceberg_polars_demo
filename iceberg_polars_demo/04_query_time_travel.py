import polars as pl                                      
from table_setup import setup_table                     

table = setup_table()                                   
snapshots = table.snapshots()                           

first_id = snapshots[0].snapshot_id                    
last_id = snapshots[-1].snapshot_id                    

first_arrow = table.scan(snapshot_id=first_id).to_arrow()  
last_arrow = table.scan(snapshot_id=last_id).to_arrow()    

first_df = pl.from_arrow(first_arrow)                  
last_df = pl.from_arrow(last_arrow)                    

print("SNAPSHOT INIZIALE")                              
print(first_df)                                        

print("SNAPSHOT FINALE")                                
print(last_df)                                         
