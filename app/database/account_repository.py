from app.database.connection import get_connection

class AccountRepository:
    def save(self, account):
        connection= get_connection()
        try:
            connection.execute(
                """
                INSERT OR REPLACE INTO accounts
                (account_id, account_holder, account_type, balance, status)
                VALUES(?, ?, ?, ?, ?)
                """,
                (
                    account.account_id,
                    account.customer_name,
                    account.account_type.value,
                    float(account.balance.amount),
                    account.status.value
                )
            )
            connection.commit()
        finally:
            connection.close()
    def get_by_id(self, account_id):
        connection= get_connection()
        try:
            cursor= connection.execute(
                "SELECT * FROM accounts WHERE account_id= ?",
                (account_id,)
            )
            return cursor.fetchone()
        finally:
            connection.close()