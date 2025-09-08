from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Notification, Message
from reporting.models import ActionLog

@receiver(post_save, sender=Notification)
def log_notification(sender, instance, created, **kwargs):
    ActionLog.objects.create(
        action_type="NOTIFICATION",
        user=instance.user,
        description=f"Notification of type {instance.type} sent to {instance.user.matricule}."
    )

@receiver(post_save, sender=Message)
def log_message(sender, instance, created, **kwargs):
    ActionLog.objects.create(
        action_type="MESSAGE",
        user=instance.sender,
        description=f"Message sent from {instance.sender.matricule} to {instance.receiver.matricule}."
    )
