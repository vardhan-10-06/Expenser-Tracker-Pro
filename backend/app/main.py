from fastapi import FastAPI, Depends, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from .database import engine, Base, get_db
from . import schemas, crud, utils, categorizer

# Create all DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# -------------------------------------------------------
#  CORS — REQUIRED FOR REACT FRONTEND
# -------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend (localhost:5173)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------------
#  ROUTES
# -------------------------------------------------------

# GET ALL TRANSACTIONS
@app.get("/transactions", response_model=List[schemas.Transaction])
def get_transactions(db: Session = Depends(get_db)):
    return crud.get_transactions(db)


# ADD NEW TRANSACTION
@app.post("/transactions", response_model=schemas.Transaction)
def add_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    return crud.create_transaction(db, transaction)


# DELETE TRANSACTION
@app.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    return crud.delete_transaction(db, transaction_id)


# -------------------------------------------------------
# UPLOAD BANK STATEMENT PDF/EXCEL
# -------------------------------------------------------
@app.post("/upload")
async def upload_statement(file: UploadFile = File(...), db: Session = Depends(get_db)):

    saved_path = utils.save_file_locally(file)

    # Extract transactions
    extracted_data = categorizer.process_file(saved_path)

    # Insert each detected transaction
    for tx in extracted_data:
        crud.create_transaction(db, tx)

    return {"status": "success", "inserted": len(extracted_data)}
