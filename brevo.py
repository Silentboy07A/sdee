import requests
import os
from dotenv import load_dotenv

load_dotenv()

def send_email(to_email, name):
    api_key = os.getenv("BREVO_API_KEY")

    headers = {
        "accept": "application/json",
        "api-key": api_key,
        "content-type": "application/json"
    }

    payload = {
        "sender": {
            "name": "Sakthi",
            "email": "hello@sakthibme.dev"
        },
        "to": [{
            "email": to_email,
            "name": name
        }],
        "subject": "Test Outreach Email",
        "htmlContent": f"<p>Hello {name}, this is a test outreach email.</p>"
    }

    response = requests.post(
        "https://api.brevo.com/v3/smtp/email",
        json=payload,
        headers=headers
    )

    return response.status_code