from rest_framework import serializers
from .models import Bus, Maintenance

class BusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bus
        fields = ['matricule', 'reg_number', 'capacity', 'driver', 'status', 'created_at']

    def validate_capacity(self, value):
        if value <= 0:
            raise serializers.ValidationError("La capacité doit être un nombre positif")
        return value

class MaintenanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Maintenance
        fields = ['matricule', 'bus', 'date', 'type', 'notes']

    def validate_date(self, value):
        from datetime import date
        if value > date.today():
            raise serializers.ValidationError("La date de maintenance ne peut pas être dans le futur")
        return value