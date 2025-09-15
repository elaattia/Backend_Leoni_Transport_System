from django.db import models
import uuid
from users.models import User

class Bus(models.Model):
    matricule = models.CharField(
        primary_key=True, max_length=20, unique=True
    ) 
    reg_number = models.CharField(max_length=50, unique=True)
    capacity = models.IntegerField()
    driver = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, limit_choices_to={'role':'DRIVER'})
    status = models.CharField(max_length=20, choices=[
        ('ACTIVE','Active'),
        ('MAINTENANCE','Maintenance'),
        ('INACTIVE','Inactive')
    ])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.matricule} - {self.reg_number}"

class Maintenance(models.Model):
    STATUT_CHOICES = (
        ('PREVUE', 'Prévue'),
        ('EN_COURS', 'En cours'),
        ('TERMINEE', 'Terminée'),
    )
    TYPE_CHOICES = (
        ('Préventive', 'Préventive'),
        ('Corrective', 'Corrective'),
        ('Réglementaire', 'Réglementaire'),
        ('Prédictive', 'Prédictive'),
        ('Rénovation', 'Rénovation'),
    )
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    type = models.CharField(max_length=100, choices=TYPE_CHOICES)
    description = models.TextField(null=True, blank=True)
    date_prevue = models.DateField()
    date_effective = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='PREVUE')
    cout = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"Maintenance {self.type} - {self.bus.matricule}"