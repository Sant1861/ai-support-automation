def classify_ticket(message: str):
    message = message.lower()

    if "refund" in message or "money back" in message:
        return "Refund"

    elif "delivery" in message or "late" in message or "not delivered" in message:
        return "Delivery Issue"

    elif "payment" in message or "charged" in message or "transaction" in message:
        return "Payment Issue"

    elif "complaint" in message or "bad service" in message:
        return "Complaint"

    else:
        return "General Inquiry"