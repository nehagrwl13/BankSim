from app.database.connection import get_connection

class TransactionRepository:
    def save(self,transaction):
        connection= get_connection()
        try:
            connection.execute(
                """
                INSERT INTO transactions
                (transaction_id, account_id, transaction_type, amount, timestamp)
                VALUES(?, ?, ?, ?, ?)
                """,
                (
                    transaction.transaction_id,
                    transaction.account_id,
                    transaction.transaction_type,
                    float(transaction.amount.amount),
                    transaction.timestamp.isoformat()
                )
            )
            connection.commit()
        finally:
            connection.close()
    
    def get_by_account_id(self, account_id):
        connection= get_connection()
        try:
            cursor= connection.execute(
                """
                SELECT * FROM transactions
                WHERE account_id= ?
                ORDER BY timestamp DESC
                """,
                (account_id,)
            )
            return cursor.fetchall()
        finally:
            connection.close()
    
    def save_many(self,transactions):
        connection= get_connection()
        try:
            for transaction in transactions:
                connection.execute(
                    """
                    INSERT INTO transactions
                    (transaction_id, account_id, transaction_type, amount, timestamp)
                    VALUES(?, ?, ?, ?, ?)
                    """,
                    (
                        transaction.transaction_id,
                        transaction.account_id,
                        transaction.transaction_type,
                        float(transaction.amount.amount),
                        transaction.timestamp.isoformat()
                    )
                )
                connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()