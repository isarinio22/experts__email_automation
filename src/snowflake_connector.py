"""
Snowflake database connection module.
"""

import os
import pandas as pd
from dotenv import load_dotenv
import snowflake.connector
from typing import List


def connect_to_snowflake(user: str, account: str, authenticator: str = "externalbrowser", **kwargs) -> snowflake.connector:
    """
    Establish and return a Snowflake connection using an authenticator (no password required).
    Example authenticator: 'externalbrowser', 'oauth', etc.
    Additional connection parameters can be passed as kwargs.
    """
    conn = snowflake.connector.connect(
        user=user,
        account=account,
        authenticator=authenticator,
        **kwargs
    )
    return conn


# Load environment variables from .env
load_dotenv()

def connect_snowflake_from_env():
    """
    Connect to Snowflake using environment variables from .env file.
    """
    return connect_to_snowflake(
        user=os.getenv("SNOWFLAKE_USER"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        authenticator=os.getenv("SNOWFLAKE_AUTHENTICATOR", "externalbrowser"),
        role=os.getenv("SNOWFLAKE_ROLE"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )
