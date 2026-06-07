# Automated Outreach Pipeline

## Overview

This project automates the outreach process by discovering leads from a company domain, enriching their contact information, and sending emails automatically.

## Workflow

Company Domain
→ Prospeo Search API
→ Lead Discovery
→ Prospeo Enrich API
→ Contact Information & Email
→ Brevo API
→ Email Delivery

## Features

* Search employees from a company domain
* Retrieve decision makers and relevant contacts
* Enrich contacts with verified email addresses
* Send automated emails using Brevo
* Command-line interface (CLI)

## Technologies Used

* Python
* Prospeo API
* Brevo API
* Requests
* Python-dotenv

## Project Structure

```text
outreach-pipeline/
│
├── main.py
├── prospeo.py
├── enrich.py
├── brevo.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
PROSPEO_API_KEY=your_prospeo_api_key
BREVO_API_KEY=your_brevo_api_key
```

## Usage

```bash
python main.py
```

Example:

```text
Enter company domain: oracle.com

Lead 1
Name: Costantino Capicotto

Lead 2
Name: Hari Kiran Mutyala

Select lead number: 2

Selected Lead:
Hari Kiran Mutyala

Email:
hari.mutyala@oracle.com

Email Status:
201
```

## APIs Used

### Prospeo Search API

Used to discover employees based on company domains.

### Prospeo Enrich API

Used to retrieve detailed contact information and verified email addresses.

### Brevo API

Used to send outreach emails automatically.

## Notes

Ocean.io was unavailable during implementation. As permitted in the assignment instructions, Prospeo was used as the lead discovery and enrichment provider.

## Author

B Sakthi
