import requests
import os
from dotenv import load_dotenv

load_dotenv()

def enrich_person(person_id):
    headers = {
        "X-KEY": os.getenv("PROSPEO_API_KEY"),
        "Content-Type": "application/json"
    }

    payload = {
        "data": {
            "person_id": person_id
        }
    }

    response = requests.post(
        "https://api.prospeo.io/enrich-person",
        headers=headers,
        json=payload
    )

    data = response.json()

    return data["person"]["email"]["email"]