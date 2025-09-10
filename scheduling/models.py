from django.db import models
import uuid
from users.models import User
from routes.models import BusRouteAssignment
from buses.models import Bus

class Reservation(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    emp = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role':'EMPLOYEE'})
    assignment = models.ForeignKey(BusRouteAssignment, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=20, choices=[
        ('CONFIRMED','Confirmed'),
        ('CANCELLED','Cancelled'),
        ('WAITING','Waiting')
    ],default="WAITING")

    def __str__(self):
        return f"Reservation {self.matricule} - {self.emp.name} ({self.status})"

class AttendanceLog(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    emp = models.ForeignKey(User, on_delete=models.CASCADE)
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=[
        ('PRESENT','Present'),
        ('ABSENT','Absent')
    ])
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.emp.name} - {self.status} on {self.timestamp}"