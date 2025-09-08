from rest_framework import serializers
from .models import User, EmergencyContact
from django.contrib.auth.hashers import make_password


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    email = serializers.EmailField(
        required=True,
        error_messages={
            "invalid": "Enter a valid email address, e.g., test@example.com."
        }
    )
    class Meta:
        model = User
        fields = ['matricule', 'name', 'email', 'password', 'role', 'phone_number', 'created_at']

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)  # ✅ hashage du mot de passe
        user.save()
        return user


class EmergencyContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmergencyContact
        fields = ['matricule', 'driver', 'name', 'phone_number', 'relation']

class LoginSerializer(serializers.Serializer):
    #email = serializers.EmailField()
    matricule = serializers.CharField()
    password = serializers.CharField(write_only=True)
