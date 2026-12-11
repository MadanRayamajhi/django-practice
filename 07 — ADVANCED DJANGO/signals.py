@'
from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

User = get_user_model()


@receiver(post_save, sender=User)
def user_saved(sender, instance, created, **kwargs):
    action = "created" if created else "updated"
    print(f"User {action}: {instance.pk}")
'@ | Set-Content "07 — ADVANCED DJANGO\signals.py" -Encoding utf8