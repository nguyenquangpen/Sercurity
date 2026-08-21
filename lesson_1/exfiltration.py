import os
import json
from datetime import datetime


LOG_FILE = "lesson_1/docs/keylog_demo.txt"
OUTBOX_FOLDER = "lesson_1/outbox"


def process_log():

    timestamp = datetime.now().strftime("%H:%M:%S")

    print(f"[{timestamp}] Collecting keyboard events")

    # Kiểm tra file log
    if not os.path.exists(LOG_FILE):

        print(f"[{timestamp}] No log file found")

        return

    with open(
        LOG_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        lines = file.readlines()


    event_count = len(lines)


    print(
        f"[{timestamp}] Preparing log for transmission"
    )

    print(
        f"[{timestamp}] Destination: SIMULATED_SERVER"
    )

    print(
        f"[{timestamp}] "
        f"{event_count} events would be transmitted"
    )

    os.makedirs(
        OUTBOX_FOLDER,
        exist_ok=True
    )

    data = {

        "student_id": "SV001",

        "event_count": event_count,

        "destination": "SIMULATED_SERVER",

        "payload": "SIMULATED_DATA"
    }

    filename = datetime.now().strftime(
        "exfil_%Y%m%d_%H%M%S.json"
    )


    output_file = os.path.join(
        OUTBOX_FOLDER,
        filename
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )
    print(
        f"[{timestamp}] "
        f"Simulation saved to {output_file}"
    )