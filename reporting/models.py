from django.db import models
import uuid
from users.models import User
from scheduling.models import Reservation

class Feedback(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    emp = models.ForeignKey(User, on_delete=models.CASCADE)
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comments = models.TextField(null=True, blank=True)

class OptimizationResult(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    date = models.DateField()
    total_distance = models.FloatField()
    total_cost = models.FloatField()
    savings = models.FloatField()
    method = models.CharField(max_length=100)

class ActionLog(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    action_type = models.CharField(max_length=50)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    description = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-timestamp"]
