import datetime
import time
print("ALARM CLOCK")
alarmhour=int(input("Enter alarm hour:"))
alarmminute=int(input("Enter alarm minute:"))
while True:
    current = datetime.datetime.now()
    if current.hour==alarmhour and current.minute==alarmminute:
        print("Alarm ringing!")
        print("Wake up!")
        break
    time.sleep(1)
