import time
from celery import shared_task

@shared_task
def generate_report(name):
    time.sleep(10)
    return f"Report generated for {name}"