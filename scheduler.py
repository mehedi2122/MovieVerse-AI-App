import schedule
import time
import subprocess
import sys

def run_update():

    print(
        "Starting Daily Update..."
    )

    subprocess.run(
        [
            sys.executable,
            "scripts/daily_update.py"
        ]
    )

    print(
        "Update Finished"
    )

schedule.every().day.at(
    "03:00"
).do(
    run_update
)

print(
    "Scheduler Running..."
)

while True:

    schedule.run_pending()

    time.sleep(60)