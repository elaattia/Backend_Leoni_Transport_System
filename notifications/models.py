from django.db import models
import uuid
from users.models import User

class Notification(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    type = models.CharField(max_length=20, choices=[
        ('ALERT','Alert'),
        ('MESSAGE','Message'),
        ('REMINDER','Reminder')
    ])
    message = models.TextField()
    status = models.CharField(max_length=20, choices=[
        ('SENT','Sent'),
        ('PENDING','Pending'),
        ('READ','Read')
    ])
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type} to {self.user.name} @ {self.sent_at}"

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