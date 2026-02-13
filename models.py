from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Trainer(Base):
    __tablename__ = "trainers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    specialties = Column(String)
    experience = Column(Integer)
    rating = Column(String)

class GymClass(Base):
    __tablename__ = "classes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    trainer_id = Column(Integer, ForeignKey("trainers.id"))
    days = Column(String)  # e.g. Mon/Wed/Fri
    time = Column(String)
    capacity = Column(Integer)
    seats_remaining = Column(Integer)

    trainer = relationship("Trainer")

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, index=True)
    member_name = Column(String)
    class_id = Column(Integer, ForeignKey("classes.id"))
    status = Column(String, default="Booked")
