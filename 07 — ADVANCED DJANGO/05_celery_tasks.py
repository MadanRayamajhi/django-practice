from celery import shared_task


@shared_task
def add_numbers(first, second):
    return first + second


@shared_task
def send_notification(message):
    print(f"Notification: {message}")
    return True