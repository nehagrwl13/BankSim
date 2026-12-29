from datetime import date, datetime
from app.models.statement import Statement
from app.models.transaction import Transaction

def test_statement_filters_transactions_by_date():
    t1= Transaction("ACC501", "DEPOSIT", "1000")
    t2= Transaction("ACC501", "WITHDRAWAL", "500")
    t3= Transaction("ACC501", "DEPOSIT", "2000")
    t1.timestamp= datetime(2026, 12, 24, 10, 0)
    t2.timestamp= datetime(2026, 12, 25, 12, 0) 
    t3.timestamp= datetime(2026, 12, 26, 14, 0)
    statement= Statement("ACC501", [t1, t2, t3])
    result= statement.get_transactions(
        date(2026, 12, 24),
        date(2026, 12, 25)
    ) 
    assert len(result)== 2
    assert t1 in result
    assert t2 in result
    assert t3 not in result
