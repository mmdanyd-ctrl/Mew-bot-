
import requests
import time

TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_GROUP_ID"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

while True:
    try:
        requests.post(url, data={
            "chat_id": CHAT_ID,
            "text": "میو"
        }, timeout=20)
    except Exception as error:
        print(error)

    time.sleep(330)
