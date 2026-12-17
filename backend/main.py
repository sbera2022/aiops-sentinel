from pathlib import Path
from backend.log_parser import parse_log_file

def main():
    print("AIOps Sentinel is running...")
    print("System status: ONLINE")

    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "sample.log"
    )

    try:
        logs = parse_log_file(file_path)

        print(f"\nTotal valid logs: {len(logs)}\n")

        for log in logs:
            print(
                f"[{log['level']}] "
                f"{log['timestamp']} - "
                f"{log['message']}"
            )

    except OSError as error:
        print(f"Unable to read log file: {error}")

if __name__ == "__main__":
    main()
