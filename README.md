# Iceberg Polars Demo

A demo of **Apache Iceberg** with **Polars** in Python for managing columnar tabular data.

## Project Structure

- `01_write_some_records.py` - Writes initial records to an Iceberg table.
- `02_read.py` - Reads data from the table.
- `03_append_new_records.py` - Appends new records to the table.
- `04_query_time_travel.py` - Queries previous versions of the data (time travel).
- `table_setup.py` - Sets up tables and necessary folders.
- `config.py` - General configuration (data path, catalog, etc.).
- `utils_io.py` - Helper functions for input/output.