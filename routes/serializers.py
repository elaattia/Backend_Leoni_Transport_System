from rest_framework import serializers
from .models import Route, Stop, BusRouteAssignment
from buses.serializers import BusSerializer

class StopSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stop
        fields = '__all__'

class RouteSerializer(serializers.ModelSerializer):
    stops = StopSerializer(many=True, read_only=True)
    class Meta:
        model = Route
        fields = '__all__'

    def validate_distance(self, value):
        if value <= 0:
            raise serializers.ValidationError("La distance doit être positive")
        return value

    def validate_est_time(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le temps estimé doit être positif")
        return value

class BusRouteAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusRouteAssignment
        fields = '__all__'