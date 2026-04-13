from pydantic import BaseModel
from datetime import date

class Sale(BaseModel):
    sale_date: date
    produto_id: str
    quantidade: int
    valor_total: float
    