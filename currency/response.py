from pydantic import BaseModel
from decimal import Decimal

class CurrencyResponse(BaseModel):
    symbol: str
    exchange_rate: float | None = None
    old_value: int | None = None
    new_value: int | None = None

class InputData(BaseModel):
    value: int | Decimal
    old_currency: str
    new_currency: str

class ErrorResponse(BaseModel):
    error: str

