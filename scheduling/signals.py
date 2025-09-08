from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from .models import Reservation, AttendanceLog
from reporting.models import ActionLog

@receiver(post_save, sender=Reservation)
def log_reservation_save(sender, instance, created, **kwargs):
    ActionLog.objects.create(
        action_type="CREATE_RESERVATION" if created else "UPDATE_RESERVATION",
        user=instance.emp,
        description=f"Reservation for employee {instance.emp.matricule} on {instance.date} {'created' if created else 'updated'}."
    )

@receiver(pre_delete, sender=Reservation)
def log_reservation_delete(sender, instance, **kwargs):
    ActionLog.objects.create(
        action_type="DELETE_RESERVATION",
        user=instance.emp,
        description=f"Reservation for employee {instance.emp.matricule} on {instance.date} deleted."
    )

@receiver(post_save, sender=AttendanceLog)
def log_attendance_save(sender, instance, created, **kwargs):
    ActionLog.objects.create(
        action_type="ATTENDANCE",
        user=instance.emp,
        description=f"Attendance for employee {instance.emp.matricule} on bus {instance.bus.registration} marked {instance.status}."
    )
