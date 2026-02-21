from fastapi import FastAPI
from classifier import classify_ticket
from router import send_to_slack
from logger import log_ticket

app = FastAPI()

@app.post("/process-ticket")
async def process_ticket(ticket: dict):
    try:
        category = classify_ticket(ticket["message"])
        send_to_slack(ticket["message"], category)
        log_ticket(ticket["message"], category)
        
        return {
            "status": "success",
            "category": category
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}