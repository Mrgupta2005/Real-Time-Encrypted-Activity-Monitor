from logger import start_logger
import os

if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True)

    print("[INFO] Logger running... DO NOT CLOSE THIS WINDOW")

    try:
        start_logger()
    except Exception as e:
        print("[CRASH]", e)