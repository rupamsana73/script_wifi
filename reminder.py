from plyer import notification
import time
from datetime import datetime

# ====== USER SETTINGS ======
reminder_message = "Study for your 5th sem exam!"
reminder_time = "18:30"   # 24-hour format (HH:MM)
# ===========================

def notify():
    notification.notify(
        title="⏰ Reminder!",
        message=reminder_message,
        timeout=10  # notification shows for 10 seconds
    )

while True:
    now = datetime.now().strftime("%H:%M")
    if now == reminder_time:
        notify()
        break
    time.sleep(30)   # check every 30 seconds
