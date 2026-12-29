import sqlite3
from pathlib import Path

DATABSE_PATH= Path(__file__).resolve().parent / "banksim.db"
def get_connection():
    connection= sqlite3.connect(DATABSE_PATH)
    connection.row_factory= sqlite3.Row
    return connection