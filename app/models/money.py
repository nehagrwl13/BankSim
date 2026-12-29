from decimal import Decimal, InvalidOperation
class Money:
    """Represents money using precise decimal arithmetic"""
    def __init__(self, amount):
        try:
            self.amount= Decimal(str(amount))
        except (InvalidOperation, ValueError):
            raise ValueError("Invalid money amount")
        if not self.amount.is_finite():
            raise ValueError("Money amount must be finite")
        if self.amount < 0:
            raise ValueError("Money cannot be negative")
        if self.amount != self.amount.quantize(Decimal("0.01")):
            raise ValueError("Money cannot have morethan two decimal places")
    def __add__(self,other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.amount + other.amount)
    def __sub__(self,other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.amount < other.amount:
            raise ValueError("Insufficient Money")
        return Money(self.amount - other.amount)
    def __eq__(self,other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount
    def __str__(self):
        return f"₹{self.amount:.2f}"        


