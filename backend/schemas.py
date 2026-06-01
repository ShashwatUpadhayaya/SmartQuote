from pydantic import BaseModel
from typing import Optional
class QuoteRequest(BaseModel):
    client_id: int
    material_sku: str
    quantity: int
    tier_name: Optional[str] = None