import time
from .celery_app import celery

@celery.task(bind=True)
def debug_task(self, duration_seconds: int = 10):
    """
    A simple task that simulates a long-running process like audio generation.
    It updates its state periodically.
    """
    self.update_state(state='PROGRESS', meta={'current': 0, 'total': duration_seconds})

    for i in range(duration_seconds):
        time.sleep(1)
        self.update_state(state='PROGRESS', meta={'current': i + 1, 'total': duration_seconds})

    return {'status': 'Completed', 'result': f'Task finished after {duration_seconds} seconds.'}

@celery.task
def another_sample_task(x, y):
    """A simple task that adds two numbers."""
    return x + y
