import os

TEXT = "Sorry, it fired every minute: I wrote five stars and my cron thought it was getting a review, not a monthly schedule."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
