from app.database.schema import create_tables
from app.database.connection import get_connection

def test_database_tables_created():
    create_tables()
    connection= get_connection()
    cursor= connection.execute(
        "SELECT name FROM sqlite_master WHERE type= 'table'"
    )
    tables= [row["name"] for row in cursor.fetchall()]
    connection.close()
    assert "accounts" in tables
    assert "transactions" in tables
