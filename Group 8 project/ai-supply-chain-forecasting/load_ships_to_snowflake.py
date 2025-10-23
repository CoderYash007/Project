import pandas as pd
import os
from snowflake.connector.pandas_tools import write_pandas
from snowflake.connector import connect

# --- Snowflake Connection Credentials ---
# Load from environment variables
SNOWFLAKE_ACCOUNT = os.getenv("SNOWFLAKE_ACCOUNT")
SNOWFLAKE_USER = os.getenv("SNOWFLAKE_USER")
SNOWFLAKE_PASSWORD = os.getenv("SNOWFLAKE_PASSWORD")
SNOWFLAKE_WAREHOUSE = "COMPUTE_WH"
SNOWFLAKE_DATABASE = "SUPPLY_CHAIN_DB"
SNOWFLAKE_SCHEMA = "RAW"

def load_csv_to_snowflake(filepath, table_name):
    """Connects to Snowflake, reads a CSV, and uploads it to a table."""
    try:
        print(f"Reading CSV file from {filepath}...")
        df = pd.read_csv(filepath)
        
        # Clean up column names (remove spaces, convert to uppercase)
        df.columns = df.columns.str.strip().str.upper()

        print("Connecting to Snowflake...")
        conn = connect(
            user=SNOWFLAKE_USER,
            password=SNOWFLAKE_PASSWORD,
            account=SNOWFLAKE_ACCOUNT,
            warehouse=SNOWFLAKE_WAREHOUSE,
            database=SNOWFLAKE_DATABASE,
            schema=SNOWFLAKE_SCHEMA
        )
        print("✅ Successfully connected to Snowflake.")

        print(f"Uploading {len(df)} rows to Snowflake table '{table_name}'...")
        # Use the write_pandas utility to upload the DataFrame
        write_pandas(conn, df, table_name, auto_create_table=True, overwrite=True)
        print("✅ Data successfully uploaded to Snowflake.")

    except Exception as e:
        print(f"❌ An error occurred: {e}")
    finally:
        if 'conn' in locals() and conn is not None:
            conn.close()
            print("Snowflake connection closed.")

# --- Main execution part ---
if __name__ == "__main__":
    # The name of your local ship data CSV file
    LOCAL_CSV_FILE = "ais_data.csv" 
    # The name of the table we will create in Snowflake
    TARGET_TABLE_NAME = "RAW_SHIP_DATA"
    
    load_csv_to_snowflake(LOCAL_CSV_FILE, TARGET_TABLE_NAME)
