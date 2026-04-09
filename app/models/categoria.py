from pydantic import BaseModel
from typing import Optional

class Categoria(BaseModel):
    name:str
    description:Optional[str] = None