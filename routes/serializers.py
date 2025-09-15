from rest_framework import serializers
from .models import Route, Stop, BusRouteAssignment
from buses.serializers import BusSerializer
from datetime import timedelta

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

    def validate(self, data):
        bus = data.get('bus')
        date_time = data.get('date_time')

        if not bus or not date_time:
            raise serializers.ValidationError("Bus et date/heure sont obligatoires.")

        qs = BusRouteAssignment.objects.filter(bus=bus)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        for a in qs:
            diff = abs((a.date_time - date_time).total_seconds()) / 3600  
            if diff < 2:  
                raise serializers.ValidationError(
                    f"Ce bus est déjà assigné à une autre route à {a.date_time} (intervalle de ±2h)."
                )

        return data