import json
from datetime import datetime

def log_ticket(message, category):
    log_data = {
        "timestamp": str(datetime.now()),
        "message": message,
        "category": category
    }

    with open("logs.json", "a") as file:
        file.write(json.dumps(log_data) + "\n")