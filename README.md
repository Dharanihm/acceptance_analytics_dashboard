# Acceptance Analytics Dashboard


## Project Overview

An end-to-end offer acceptance tracking dashboard that analyzes candidate offer lifecycle data.

The system tracks:

- Total offers
- Accepted offers
- Pending offers
- Rejected offers
- Acceptance rate
- Offer authenticity verification


## Features

### Acceptance Analytics

Dashboard provides:

- Acceptance percentage
- Offer funnel metrics
- Candidate status tracking


### eSign Tamper Evidence

Each accepted offer generates a SHA256 signature hash.

The verification system compares:

Stored signature

vs

New generated signature


This proves whether the offer data was modified.



## Tech Stack

Backend:
- Python
- Flask

Database:
- SQLite

Frontend:
- HTML
- CSS
- Chart.js




## Dashboard Screenshots


### 1. Acceptance Analytics Dashboard

Displays live acceptance metrics generated from offer records:

- Total offers
- Accepted offers
- Pending offers
- Rejected offers
- Acceptance rate


![Acceptance Analytics](screenshots/acceptance_analytics.png)



### 2. Offer Records Tracking

Displays candidate offer records with their current status and verification option.


![Offer Records](screenshots/offer_records.png)



### 3. Signature Verification

Shows SHA256 signature verification proving that the offer data is authentic and has not been modified.


![Signature Verification](screenshots/signature_verification.png)



## Demo Workflow


1. Add candidate offer details

2. Offer information is stored in SQLite database

3. Dashboard automatically updates acceptance analytics

4. Verify offer signature

5. System confirms offer authenticity



## Deployment


The application is deployed using Render.


Start command:



## Run Locally


Install dependencies:
