Monitors Cowglen BRS tee sheets and sends email alerts when a full 4-ball becomes available within a specified time range. This can be amended for any golf course that uses the BRS booking system.

Features
BRS login
Full 4-ball detection
Time window filtering
Email notifications
Continuous polling
Setup
Create a .env file:

BRS_USERNAME=
BRS_PASSWORD=

SENDER_EMAIL=
EMAIL_PASSWORD=
Install dependencies:

pip install requests beautifulsoup4 python-dotenv
Run:

python main.py