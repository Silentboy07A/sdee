import requests
import os
from dotenv import load_dotenv

load_dotenv()

def search_people(domain):
    headers = {
        "X-KEY": os.getenv("PROSPEO_API_KEY"),
        "Content-Type": "application/json"
    }

    payload = {
        "page": 1,
        "filters": {
            "company": {
                "websites": {
                    "include": [domain]
                }
            }
        }
    }

    response = requests.post(
        "https://api.prospeo.io/search-person",
        headers=headers,
        json=payload
    )

    return response.json()["results"]