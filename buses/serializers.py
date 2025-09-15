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
    
    def validate_driver(self, value):
        if value and Bus.objects.filter(driver=value).exclude(matricule=self.instance.matricule if self.instance else None).exists():
            raise serializers.ValidationError("Ce chauffeur est déjà assigné à un autre bus.")
        return value
    
    

class MaintenanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Maintenance
        fields = [
            'matricule', 'bus', 'type', 'description',
            'date_prevue', 'date_effective', 'statut', 'cout'
        ]

    def validate_date_prevue(self, value):
        from datetime import date
        if value < date.today():
            raise serializers.ValidationError("La date prévue ne peut pas être dans le passé")
        return value

    def create(self, validated_data):
        maintenance = super().create(validated_data)
        bus = maintenance.bus
        bus.status = "MAINTENANCE"
        bus.save()
        return maintenance

    def update(self, instance, validated_data):
        maintenance = super().update(instance, validated_data)
        maintenance.bus.status = "MAINTENANCE"
        maintenance.bus.save()
        return maintenance