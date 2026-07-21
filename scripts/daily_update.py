import subprocess
import sys
import os
from datetime import datetime

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

LOG_PATH = os.path.join(
    BASE_DIR,
    "logs",
    "daily_update.log"
)

scripts = [

    "update_movies_master.py",

    "build_metadata.py",

    "train_content_model.py",

    "train_svd_model.py",

    "build_popular_movies.py"

]

# Create Log Entry

with open(
    LOG_PATH,
    "a",
    encoding="utf-8"
) as log:

    log.write(
        f"\n\n{'='*50}\n"
    )

    log.write(
        f"Update Time: {datetime.now()}\n"
    )

    log.write(
        "Daily Update Started\n\n"
    )

for script in scripts:

    print(
        f"\nRunning {script}"
    )

    result = subprocess.run(

        [
            sys.executable,
            os.path.join(
                BASE_DIR,
                "scripts",
                script
            )
        ],

        capture_output=True,

        text=True

    )

    # Save Execution Log

    with open(
        LOG_PATH,
        "a",
        encoding="utf-8"
    ) as log:

        log.write(
            f"\n----- {script} -----\n"
        )

        log.write(
            result.stdout
        )

        if result.stderr:

            log.write(
                "\nERROR:\n"
            )

            log.write(
                result.stderr
            )

print(
    "\n✅ Daily Update Complete"
)

with open(
    LOG_PATH,
    "a",
    encoding="utf-8"
) as log:

    log.write(
        "\nDaily Update Complete\n"
    )