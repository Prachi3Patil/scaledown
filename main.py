from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from schemas import ChatRequest
from intent import detect_intent
from services import (
    get_compressed_schedule,
    get_trainer_summary,
    book_class,
    cancel_booking,
)
from models import Trainer, GymClass

app = FastAPI()

Base.metadata.create_all(bind=engine)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/chat")
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    intent = detect_intent(request.message)

    if intent == "schedule":
        return {"response": get_compressed_schedule(db)}

    elif intent == "trainer":
        return {"response": get_trainer_summary(db)}

    elif intent == "book":
        return {"response": book_class(db, request.message, request.member_name)}

    elif intent == "cancel":
        return {"response": cancel_booking(db, request.member_name)}

    else:
        return {
            "response": "I can help you book classes, check schedule, or view trainers!"
        }
