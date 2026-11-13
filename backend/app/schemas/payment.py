from datetime import datetime

from pydantic import BaseModel


class PaymentMethod(BaseModel):
    id: int
    method_type: str
    registered_at: datetime

    class Config:
        from_attributes = True


class PaymentTokenizeRequest(BaseModel):
    method_type: str
    payload: str


class PaymentTokenizeResponse(BaseModel):
    method_id: int
    token: str
