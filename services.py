from sqlalchemy.orm import Session
from models import GymClass, Booking, Trainer

# 🔹 Compressed Schedule Summary
def get_compressed_schedule(db: Session):
    classes = db.query(GymClass).all()
    summary = []

    for c in classes:
        summary.append(
            f"{c.name} – {c.days} – {c.time} – {c.seats_remaining} seats left"
        )

    return "\n".join(summary)


# 🔹 Compressed Trainer Summary
def get_trainer_summary(db: Session):
    trainers = db.query(Trainer).all()
    summary = []

    for t in trainers:
        summary.append(
            f"{t.name} – {t.experience} yrs – {t.specialties} – Rating {t.rating}"
        )

    return "\n".join(summary)


# 🔹 Booking Logic
def book_class(db: Session, class_name: str, member_name: str):
    gym_class = db.query(GymClass).filter(GymClass.name.ilike(f"%{class_name}%")).first()

    if not gym_class:
        return "Class not found."

    if gym_class.seats_remaining <= 0:
        return "No seats available."

    gym_class.seats_remaining -= 1

    booking = Booking(member_name=member_name, class_id=gym_class.id)
    db.add(booking)
    db.commit()

    return f"✅ Booked {gym_class.name} on {gym_class.days} at {gym_class.time}."


# 🔹 Cancel Booking
def cancel_booking(db: Session, member_name: str):
    booking = db.query(Booking).filter(
        Booking.member_name == member_name,
        Booking.status == "Booked"
    ).first()

    if not booking:
        return "No active booking found."

    booking.status = "Cancelled"
    db.commit()

    return "❌ Booking cancelled."
