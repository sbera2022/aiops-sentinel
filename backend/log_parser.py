from datetime import datetime

VALID_LEVELS = {
    "DEBUG",
    "INFO",
    "WARNING",
    "ERROR",
    "CRITICAL"
}

def parse_log_line(line):
    parts = line.strip().split(maxsplit=3)

    if len(parts) != 4:
        return None

    date, time, level, message = parts
    timestamp = f"{date} {time}"

    try:
        datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None

    if level not in VALID_LEVELS:
        return None

    return {
        "timestamp": timestamp,
        "level": level,
        "message": message
    }

def parse_log_file(log_file):
    logs = []

    with open(log_file, "r", encoding="utf-8") as file:
        for line in file:
            parsed_log = parse_log_line(line)

            if parsed_log is not None:
                logs.append(parsed_log)

    return logs

def get_invalid_logs(file_path):
    pass
