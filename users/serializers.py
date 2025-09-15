from rest_framework import serializers
from .models import User, EmergencyContact
from django.contrib.auth.hashers import make_password


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    old_password = serializers.CharField(write_only=True, required=False)
    email = serializers.EmailField(
        required=True,
        error_messages={
            "invalid": "Enter a valid email address, e.g., test@example.com."
        }
    )
    class Meta:
        model = User
        fields = ['matricule', 'name', 'email', 'password', 'old_password', 'role', 'phone_number', 'created_at','is_superuser']
        read_only_fields = ['created_at', 'is_superuser']

    def create(self, validated_data):
        password = validated_data.pop("password", None)
        user = User(**validated_data)
        if password:
            user.set_password(password)
        user.save()
        return user
    
    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)
        old_password = validated_data.pop("old_password", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            if not old_password:
                raise serializers.ValidationError({"old_password": "Ancien mot de passe requis"})
            if not instance.check_password(old_password):
                raise serializers.ValidationError({"old_password": "Ancien mot de passe incorrect"})
            instance.set_password(password)
        instance.save()
        return instance


class EmergencyContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmergencyContact
        fields = ['matricule', 'driver', 'name', 'phone_number', 'relation']

class LoginSerializer(serializers.Serializer):
    matricule = serializers.CharField()
    password = serializers.CharField(write_only=True)