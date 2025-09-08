from rest_framework import serializers
from .models import Notification, Message
from users.models import User

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'

class MessageSerializer(serializers.ModelSerializer):
    sender = serializers.HiddenField(default=serializers.CurrentUserDefault())
    receiver = serializers.PrimaryKeyRelatedField(queryset=User.objects.filter(role="ADMIN"), required=False)
    class Meta:
        model = Message
        fields = '__all__'
