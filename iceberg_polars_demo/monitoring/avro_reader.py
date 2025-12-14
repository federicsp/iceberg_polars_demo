import os
from fastavro import reader

folder = "iceberg_data/demo/users/metadata"  
all_records = []                               


for filename in os.listdir(folder):            
    if filename.endswith(".avro"):             
        file_path = os.path.join(folder, filename)  
        with open(file_path, "rb") as f:      
            avro_reader = reader(f)           
            all_records.extend(list(avro_reader))  

for record in all_records:                     
    print(record)                              
