LOG_FILE = "lesson_1/docs/keylog_demo.txt"


def save_key(timestamp, key):
    with open(
        LOG_FILE,
        "a",
        encoding="utf-8"
    ) as file:

        file.write(
            f"[{timestamp}] {key}\n"
        )