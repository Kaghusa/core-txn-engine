from pydantic import BaseModel

class TransactionCreate(BaseModel):
    amount: float
    currency: str

class TransactionResponse(BaseModel):
    id: str
    amount: float
    currency: str
    status: str

    class Config:
        from_attributes = True
