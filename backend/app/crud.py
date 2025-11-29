# crud.py
from sqlalchemy.orm import Session
from . import models, schemas

def create_transaction(db: Session, tx: schemas.TransactionCreate):
    db_tx = models.Transaction(
        title=tx.title,
        amount=tx.amount,
        type=tx.type.lower(),
        category=tx.category or "Uncategorized",
        source=tx.source or "manual"
    )
    db.add(db_tx)
    db.commit()
    db.refresh(db_tx)
    return db_tx

def get_transactions(db: Session, skip: int=0, limit: int=1000):
    return db.query(models.Transaction).order_by(models.Transaction.created_at).offset(skip).limit(limit).all()

def delete_transaction(db: Session, tx_id: int):
    obj = db.query(models.Transaction).filter(models.Transaction.id==tx_id).first()
    if obj:
        db.delete(obj)
        db.commit()
        return True
    return False

