from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import Waitlist

Base.metadata.create_all(bind=engine)  # Create SQL tables automatically

app = FastAPI()

@app.get("/")
def root():
    return {"message": "HabiPay API running!"}

@app.post("/waitlist/add")
def add_to_waitlist(
    name: str,
    email: str,
    phone: str,
    user_type: str,
    db: Session = Depends(get_db)
):
    new_entry = Waitlist(
        name=name,
        email=email,
        phone=phone,
        user_type=user_type
    )
    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)
    return {"status": "success", "data": new_entry}
