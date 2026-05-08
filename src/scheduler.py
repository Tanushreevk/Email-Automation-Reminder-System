import schedule
import time
import subprocess
import sys

def run_automation():

    print("\nRunning Email Automation System...\n")

    # Use current virtual environment Python
    subprocess.run([sys.executable, "main.py"])

# TEST MODE
schedule.every(1).minutes.do(run_automation)

print("Scheduler Started...")
print("Waiting for scheduled time...\n")

while True:

    schedule.run_pending()

    time.sleep(1)