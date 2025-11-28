from db import SessionDep
from fastapi import APIRouter, HTTPException, Query, status
from models import Customer
from models import Transaction, TransactionCreate
from sqlmodel import select


router = APIRouter()


@router.post(
    "/transactions",
    status_code=status.HTTP_201_CREATED,
    tags=["transactions"]
)
async def create_transaction(
    transaction_data: TransactionCreate, session: SessionDep
):
    transaction_data_dict = transaction_data.model_dump()
    customer = session.get(Customer, transaction_data_dict.get("customer_id"))
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )
    transaction_db = Transaction.model_validate(transaction_data_dict)
    session.add(transaction_db)
    session.commit()
    session.refresh(transaction_db)
    return transaction_db


@router.get("/transactions", tags=["transactions"])
async def list_transactions(
    session: SessionDep,
    skip: int = Query(0, description="Amount of records to skip"),
    limit: int = Query(20, description="Maximum number of records to return")
):
    query = select(Transaction).offset(skip).limit(limit)
    transactions = session.exec(query).all()
    return transactions
