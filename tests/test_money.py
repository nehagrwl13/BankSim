import pytest
from app.models.money import Money
def test_money_addition():
    result= Money("100") + Money("50")
    assert result == Money("150")
def test_money_subtraction():
    result= Money("100") - Money("40")
    assert result == Money("60")
def test_negative_money_rejected():
    with pytest.raises(ValueError):
        Money("-100")
def test_invalid_decimal_places_rejected():
    with pytest.raises(ValueError):
        Money("10.555")
def test_insufficient_money_rejected():
    with pytest.raises(ValueError):
        Money("50") - Money("100")        
