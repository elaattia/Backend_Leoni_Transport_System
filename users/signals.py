from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from .models import User
from reporting.models import ActionLog  # modèle de log global

@receiver(post_save, sender=User)
def log_user_save(sender, instance, created, **kwargs):
    if created:
        ActionLog.objects.create(
            action_type="CREATE_USER",
            user=instance,
            description=f"User {instance.matricule} - {instance.name} created."
        )
    else:
        ActionLog.objects.create(
            action_type="UPDATE_USER",
            user=instance,
            description=f"User {instance.matricule} - {instance.name} updated."
        )

@receiver(pre_delete, sender=User)
def log_user_delete(sender, instance, **kwargs):
    ActionLog.objects.create(
        action_type="DELETE_USER",
        user=instance,
        description=f"User {instance.matricule} - {instance.name} deleted."
    )
