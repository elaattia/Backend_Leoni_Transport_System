from rest_framework import serializers
from .models import Reservation, AttendanceLog
from .models import RouteRequest

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'

    def validate_date(self, value):
        from datetime import date
        if value < date.today():
            raise serializers.ValidationError("La date de réservation ne peut pas être dans le passé.")
        return value

class AttendanceLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceLog
        fields = '__all__'

class RouteRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = RouteRequest
        fields = '__all__'
        read_only_fields = ['employee', 'status', 'admin_response', 'created_at']