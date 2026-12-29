from app.database.connection import get_connection

def create_tables():
    connection= get_connection()

    try:
        connection.execute("""
        CREATE TABLE IF NOT EXISTS accounts(
        account_id TEXT PRIMARY KEY,
        account_holder TEXT NOT NULL,
        account_type TEXT NOT NULL,
        balance REAL NOT NULL,
        status TEXT NOT NULL
        )
    """)
        
        connection.execute("""
        CREATE TABLE IF NOT EXISTS transactions(
        transaction_id TEXT PRIMARY KEY,
        account_id TEXT NOT NULL,
        transaction_type TEXT NOT NULL,
        amount REAL NOT NULL,
        timestamp TEXT NOT NULL,
        FOREIGN KEY (account_id) REFERENCES accounts(account_id)
        )
    """)
        connection.commit()
    finally:
        connection.close()