from rest_framework import serializers
from .models import Tracking

class TrackingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tracking
        fields = ['matricule', 'bus', 'latitude', 'longitude', 'speed', 'timestamp']
