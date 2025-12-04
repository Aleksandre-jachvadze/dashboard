import threading
import time
from datetime import datetime
from models import list_users, fetch_latest_user_data, add_alert
from utils.alerts import generate_alerts_from_record

_stop_flag = False

def background_worker(app=None, interval_seconds=60):
    """
    Periodically check latest data for each user and generate alerts.
    interval_seconds default 60 (for demo). In production set to e.g. 3600 (hourly) or daily.
    """
    with app.app_context() if app else dummy_context():
        while not _stop_flag:
            users = list_users()
            for u in users:
                user_id = u[0]
                latest = fetch_latest_user_data(user_id)
                msgs = generate_alerts_from_record(latest)
                for m in msgs:
                    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    add_alert(user_id, timestamp, m)
            time.sleep(interval_seconds)

# helper for safety if app not provided
class dummy_context:
    def __enter__(self):
        return None
    def __exit__(self, exc_type, exc, tb):
        return False

_thread = None

def start_background_thread(app, interval_seconds=60):
    global _thread
    if _thread is None:
        _thread = threading.Thread(target=background_worker, args=(app, interval_seconds), daemon=True)
        _thread.start()

def stop_background_thread():
    global _stop_flag
    _stop_flag = True
