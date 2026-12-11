from django.conf import settings
from django.core.mail import send_mail


def send_notification_email(subject, message, recipient_email):
    return send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[recipient_email],
        fail_silently=False,
    )