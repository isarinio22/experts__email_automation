"""
Data extraction utilities for Snowflake queries.
"""

import pandas as pd
from snowflake_connector import connect_snowflake_from_env


def extract_data_as_dataframe(query: str) -> pd.DataFrame:
    """
    Extract query results from Snowflake as a pandas DataFrame.
    
    Args:
        query: SQL query to execute
        
    Returns:
        pd.DataFrame: Query results as a DataFrame
    """
    # Connect to Snowflake
    conn = connect_snowflake_from_env()
    
    try:
        # Execute query and get results as DataFrame
        df = pd.read_sql(query, conn)
        return df
        
    finally:
        # Always close the connection
        conn.close()
