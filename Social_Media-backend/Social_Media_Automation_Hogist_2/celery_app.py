import os
import sys
from datetime import timedelta
from celery import Celery
from dotenv import load_dotenv

# ✅ Load environment variables first
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# ✅ Import after loading .env
from config import Config

# ✅ UTF-8 logs (Windows safe)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# ✅ Ensure uploads folder exists
os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

# ✅ Debug print to verify Redis URL
print(f"🔍 Redis URL being used by Celery: {Config.REDIS_URL}")

# ✅ Initialize Celery
celery_app = Celery(
    "celery_app",
    broker=Config.REDIS_URL,
    backend=Config.REDIS_URL,
    include=["tasks"]
)

# ✅ Celery Configuration
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    beat_schedule_timezone="UTC",

    # Retry & reliability
    broker_connection_retry_on_startup=True,
    worker_send_task_events=True,
    task_track_started=True,

    # Scheduled Tasks
    beat_schedule={
        "monitor-instagram-post-status-every-5-minutes": {
            "task": "tasks.monitor_instagram_post_status",
            "schedule": timedelta(minutes=5),
            "args": (),
        },
    },

    # Logging improvements
    worker_hijack_root_logger=False,
    worker_redirect_stdouts_level="INFO",
)

# ✅ Broker reliability
celery_app.conf.broker_transport_options = {"visibility_timeout": 3600}
celery_app.conf.result_expires = 3600