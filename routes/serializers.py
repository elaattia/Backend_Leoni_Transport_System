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

class BusRouteAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusRouteAssignment
        fields = '__all__'
