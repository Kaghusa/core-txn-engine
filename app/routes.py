from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas, services

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#Health Check
@router.get("/health")
def health():
    return {"status": "ok"}


#Create Transaction
@router.post("/transactions", response_model=schemas.TransactionResponse)
def create_transaction(
    tx: schemas.TransactionCreate,
    db: Session = Depends(get_db),
    idempotency_key: str = Header(default=None)
):
    if not idempotency_key:
        raise HTTPException(status_code=400, detail="Idempotency-Key header required")

    existing = db.query(models.Transaction).filter_by(id=idempotency_key).first()
    if existing:
        return existing

    transaction = models.Transaction(
        id=idempotency_key,
        amount=tx.amount,
        currency=tx.currency
    )

    transaction = services.process_transaction(transaction)

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return transaction


#Get Transactions
@router.get("/transactions", response_model=list[schemas.TransactionResponse])
def get_transactions(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return db.query(models.Transaction).offset(skip).limit(limit).all()
