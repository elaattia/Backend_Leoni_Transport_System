from django.db import models
import uuid
from users.models import User

class Notification(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    type = models.CharField(max_length=30, choices=[
        ('ALERT', 'Alerte'),
        ('MESSAGE', 'Message'),
        ('REMINDER', 'Rappel'),
        ('RESERVATION_REQUEST', 'Demande de réservation'),
        ('RESERVATION_RESPONSE', 'Réponse réservation'),
    ])
    message = models.TextField()
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE, related_name="notifications") 
    cible_role = models.CharField(max_length=20, null=True, blank=True)  
    status = models.CharField(max_length=20, choices=[
        ('SENT','Envoyé'),
        ('PENDING','En attente'),
        ('READ','Lu')
    ], default="SENT")
    sent_at = models.DateTimeField(auto_now_add=True)
    viewed_by = models.ManyToManyField(User, related_name='viewed_notifications', blank=True)

    def __str__(self):
        return f"{self.get_type_display()} to {self.user or self.cible_role} @ {self.sent_at}"

class Message(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sender = models.ForeignKey(User, related_name="sent_messages", on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name="received_messages", on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[
        ('SENT','Sent'),
        ('READ','Read'),
        ('ARCHIVED','Archived')
    ],default="SENT")

    def __str__(self):
        return f"{self.sender.name} -> {self.receiver.name} @ {self.timestamp}"