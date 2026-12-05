import time
print("STOPWATCH")
input("Press Enter to start the stopwatch...")
start=time.time()
input("Press Enter to stop the stopwatch...")
end=time.time()
elapsed=end-start
print("Elapsed Time:", elapsed, "seconds")
