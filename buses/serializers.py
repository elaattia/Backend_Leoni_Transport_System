from rest_framework import serializers
from .models import Bus, Maintenance

class BusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bus
        fields = ['matricule', 'reg_number', 'capacity', 'driver', 'status', 'created_at']

class MaintenanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Maintenance
        fields = ['matricule', 'bus', 'date', 'type', 'notes']
