class Statement:
    """Represents an account statement"""
    def __init__(self, account_id, transactions):
        self.account_id=account_id
        self.transactions= transactions
    
    def get_transactions(self, start_date, end_date):
        filtered_transactions= []
        for transaction in self.transactions:
            transaction_date= transaction.timestamp.date()
            if start_date<= transaction_date<= end_date:
                filtered_transactions.append(transaction)
        return filtered_transactions

