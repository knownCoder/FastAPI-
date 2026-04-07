from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
from database import engine, Base
import models , post
import schemas

myApp = FastAPI()
Base.metadata.create_all(bind=engine)

@myApp.get("/health")
def showSystemHealth():
    return "App Running"

@myApp.get("/checkconection")
def read_items(db: Session = Depends(get_db)):
    # Perform database operations using 'db'
    return {"status": db.is_active}

@myApp.post("/user/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(name=user.name, email=user.email, phone_number=user.phone_number)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@myApp.get("/user/")
def get_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users