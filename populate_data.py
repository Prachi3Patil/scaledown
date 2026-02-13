from database import SessionLocal, Base, engine
from models import Trainer, GymClass

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Add sample trainers
trainer1 = Trainer(name="Anna Smith", specialties="Yoga, Mobility", experience=8, rating="4.8")
trainer2 = Trainer(name="Mike Johnson", specialties="HIIT, Strength", experience=6, rating="4.7")

db.add_all([trainer1, trainer2])
db.commit()

# Add sample classes
class1 = GymClass(
    name="Yoga",
    trainer_id=trainer1.id,
    days="Mon/Wed/Fri",
    time="6:00 AM",
    capacity=20,
    seats_remaining=20
)

class2 = GymClass(
    name="HIIT",
    trainer_id=trainer2.id,
    days="Tue/Thu",
    time="7:00 AM",
    capacity=15,
    seats_remaining=15
)

db.add_all([class1, class2])
db.commit()
db.close()

print("✅ Sample data added successfully!")
