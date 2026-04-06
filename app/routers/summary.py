from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db import SessionL
from app import models
from app.deps import check_role

r = APIRouter(prefix="/summary")


# DB dependency
def get_db():
    db = SessionL()
    try:
        yield db
    finally:
        db.close()


# BASIC SUMMARY
@r.get("/")
def get_summary(
    db: Session = Depends(get_db),
    user=Depends(check_role("analyst"))
):
    total_income = db.query(func.sum(models.Record.amount))\
        .filter(models.Record.type == "income")\
        .scalar() or 0

    total_expense = db.query(func.sum(models.Record.amount))\
        .filter(models.Record.type == "expense")\
        .scalar() or 0

    balance = total_income - total_expense

    raw_data = db.query(
        models.Record.category,
        func.sum(models.Record.amount)
    ).group_by(models.Record.category).all()

    category_data = []
    for item in raw_data:
        category_data.append({
            "category": item[0],
            "total": item[1]
        })

    return {
        "income": total_income,
        "expense": total_expense,
        "balance": balance,
        "categories": category_data
    }


# RECENT RECORDS
@r.get("/recent")
def get_recent_records(
    db: Session = Depends(get_db),
    user=Depends(check_role("analyst"))
):
    recent_data = db.query(models.Record)\
        .order_by(models.Record.id.desc())\
        .limit(5)\
        .all()

    return {"recent": recent_data}


# ✅ MONTHLY SUMMARY (UPDATED)
@r.get("/monthly")
def get_monthly_summary(
    db: Session = Depends(get_db),
    user=Depends(check_role("analyst"))
):
    raw = db.query(
        models.Record.date,
        func.sum(models.Record.amount)
    ).group_by(models.Record.date).all()

    monthly_data = []

    for row in raw:
        monthly_data.append({
            "date": row[0],
            "total": row[1]
        })

    return {"monthly": monthly_data}