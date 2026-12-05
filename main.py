import os
import time
import requests

from bs4 import BeautifulSoup
from dotenv import load_dotenv
from pathlib import Path

from mail_alert import send_alert


# ======================
# LOAD ENVIRONMENT
# ======================

env_path = Path(".env")
load_dotenv(dotenv_path=env_path)

USERNAME = os.getenv("BRS_USERNAME")
PASSWORD = os.getenv("BRS_PASSWORD")


# ======================
# CONFIGURATION
# ======================

COURSE_ID = 1

WATCH_DATE = "2026/12/07"

START_TIME = "11:00"
END_TIME = "11:10"

POLL_INTERVAL = 300  # 5 minutes


# ======================
# TRACK ALREADY ALERTED
# ======================

ALREADY_ALERTED = set()


# ======================
# CHECK BRS
# ======================

def check_availability():

    session = requests.Session()

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    login_url = "https://members.brsgolf.com/cowglen/login"

    # Login page
    response = session.get(
        login_url,
        headers=headers
    )

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    token = soup.find(
        "input",
        {"name": "login_form[_token]"}
    )["value"]

    # Login
    payload = {
        "login_form[username]": USERNAME,
        "login_form[password]": PASSWORD,
        "login_form[_token]": token
    }

    login_response = session.post(
        login_url,
        data=payload,
        headers=headers,
        allow_redirects=True
    )

    if "login" in login_response.url.lower():
        print("❌ Login failed")
        return

    year, month, day = WATCH_DATE.split("/")

    data_url = (
        f"https://members.brsgolf.com/cowglen/"
        f"tee-sheet/data/{COURSE_ID}/{year}/{month}/{day}"
    )

    response = session.get(
        data_url,
        headers=headers
    )

    data = response.json()

    print(f"Checking {WATCH_DATE}...")

    for time_slot, details in data["times"].items():

        if "tee_time" not in details:
            continue

        if not (START_TIME <= time_slot <= END_TIME):
            continue

        tee_time = details["tee_time"]

        bookable = tee_time.get(
            "bookable",
            False
        )

        participants = tee_time.get(
            "participants",
            []
        )

        # Empty tee time
        if len(participants) == 0:
            spaces_free = 4

        else:
            spaces_free = sum(
                1
                for p in participants
                if p.get("name") is None
            )

        if bookable and spaces_free == 4:

            print(
                f"🚨 FULL 4-BALL AVAILABLE: {time_slot}"
            )

            if time_slot not in ALREADY_ALERTED:

                send_alert(
                    "🚨 Cowglen 4-Ball Available",
                    f"""
Date: {WATCH_DATE}
Time: {time_slot}

A full 4-ball has become available.

Log into BRS immediately to book it.
"""
                )

                ALREADY_ALERTED.add(time_slot)

        else:
            print(
                f"{time_slot} - {spaces_free} spaces free"
            )


# ======================
# MAIN LOOP
# ======================

while True:

    try:

        print()
        print("=" * 50)
        print("Checking for availability...")
        print("=" * 50)

        check_availability()

    except Exception as e:

        print(f"ERROR: {e}")

    print(
        f"Waiting {POLL_INTERVAL} seconds..."
    )

    time.sleep(POLL_INTERVAL)