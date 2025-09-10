from rest_framework import serializers
from .models import Reservation, AttendanceLog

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