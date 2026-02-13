def detect_intent(message: str):
    msg = message.lower()

    if "book" in msg:
        return "book"
    elif "cancel" in msg:
        return "cancel"
    elif "schedule" in msg or "time" in msg:
        return "schedule"
    elif "trainer" in msg:
        return "trainer"
    else:
        return "general"
