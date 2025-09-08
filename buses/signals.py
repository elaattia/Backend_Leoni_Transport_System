from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from .models import Bus, Maintenance
from reporting.models import ActionLog
from users.models import User

@receiver(post_save, sender=Bus)
def log_bus_save(sender, instance, created, **kwargs):
    ActionLog.objects.create(
        action_type="CREATE_BUS" if created else "UPDATE_BUS",
        user=None,  # optionnel, on peut mettre admin qui a fait l'action
        description=f"Bus {instance.registration} {'created' if created else 'updated'}."
    )

@receiver(pre_delete, sender=Bus)
def log_bus_delete(sender, instance, **kwargs):
    ActionLog.objects.create(
        action_type="DELETE_BUS",
        user=None,
        description=f"Bus {instance.registration} deleted."
    )

@receiver(post_save, sender=Maintenance)
def log_maintenance_save(sender, instance, created, **kwargs):
    ActionLog.objects.create(
        action_type="CREATE_MAINTENANCE" if created else "UPDATE_MAINTENANCE",
        user=None,
        description=f"Maintenance for bus {instance.bus.registration} {'created' if created else 'updated'}."
    )
