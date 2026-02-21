import requests
import os
from dotenv import load_dotenv

load_dotenv()

SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK")

def send_to_slack(message, category):
    payload = {
        "text": f"New {category} Ticket:\n{message}"
    }

    requests.post(SLACK_WEBHOOK, json=payload)