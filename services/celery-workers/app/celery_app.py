import os
from celery import Celery
from dotenv import load_dotenv

load_dotenv()

# It's a good practice to use environment variables for configuration.
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery = Celery(
    "musicverse_worker",
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=["app.tasks"],
)

celery.conf.update(
    task_track_started=True,
    broker_connection_retry_on_startup=True,
)

if __name__ == "__main__":
    celery.start()
