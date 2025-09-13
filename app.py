import os
from datetime import datetime


def rotate_log(log_file):
    # Rotate the log if it exists
    if os.path.exists(log_file):
        os.replace(log_file, log_file + ".1")

    # Get the current timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Write the new log entry with timestamp
    with open(log_file, "w") as f:
        f.write(f"[{timestamp}] New log\n")


rotate_log("app.log")
