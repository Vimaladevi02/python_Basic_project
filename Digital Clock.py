import datetime
import time
print("DIGITAL CLOCK")
while True:
    current = datetime.datetime.now()
    print(current.hour,":",current.minute,":",current.second)
    time.sleep(1)
