import time
import requests
from config import 7972574492:AAHtlXmdk6rOxEXzX2zxqZ_A19CaswThRLE, 8042356386
from system_info import get_system_info, get_battery

URL = f"https://api.telegram.org/bot{7972574492:AAHtlXmdk6rOxEXzX2zxqZ_A19CaswThRLE}/sendMessage"

def send_message(text):
    requests.post(URL, data={
        "chat_id": 8042356386,
        "text": text
    })

def main():
    send_message("✅ Phone Monitor Bot Started")

    while True:
        info = get_system_info()
        battery = get_battery()

        message = info + "\n🔋 Battery Status:\n" + battery
        send_message(message)

        time.sleep(3600)  # প্রতি ১ ঘণ্টা পর

if __name__ == "__main__":
    main()