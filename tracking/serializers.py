from rest_framework import serializers
from .models import Tracking

class TrackingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tracking
        fields = ['matricule', 'bus', 'latitude', 'longitude', 'speed', 'timestamp']

    def validate_speed(self, value):
        if value < 0:
            raise serializers.ValidationError("La vitesse ne peut pas être négative.")
        return value