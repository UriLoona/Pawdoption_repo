from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in, user_logged_out
from .models import acc_log

@receiver(user_logged_in)
def log_user_login(sender, request, user, **kwargs):
    acc_log.objects.create(
        user=user,
        action="Logged in"
    )

@receiver(user_logged_out)
def log_user_logout(sender, request, user, **kwargs):
    acc_log.objects.create(
        user=user,
        action="Logged out"
    )