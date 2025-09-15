from rest_framework import serializers
from .models import Notification, Message
from users.models import User

class NotificationSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source="user.name", read_only=True)
    user_matricule = serializers.CharField(source="user.matricule", read_only=True)
    class Meta:
        model = Notification
        fields = ['matricule', 'type', 'message', 'user', 'cible_role', 'status', 'sent_at', 'user_name', 'user_matricule', 'viewed_by']
        read_only_fields = ['sent_at', 'user_name', 'user_matricule']

class MessageSerializer(serializers.ModelSerializer):
    sender = serializers.HiddenField(default=serializers.CurrentUserDefault())
    receiver = serializers.PrimaryKeyRelatedField(queryset=User.objects.filter(role="ADMIN"), required=False)
    class Meta:
        model = Message
        fields = '__all__'

    def validate_content(self, value):
        if not value.strip():
            raise serializers.ValidationError("Le contenu du message ne peut pas être vide.")
        return value