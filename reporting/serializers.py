from rest_framework import serializers
from .models import Feedback, OptimizationResult, ActionLog

class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = '__all__'

class OptimizationResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = OptimizationResult
        fields = '__all__'


class ActionLogSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source="user.name", read_only=True)
    user_matricule = serializers.CharField(source="user.matricule", read_only=True)

    class Meta:
        model = ActionLog
        fields = ['matricule', 'action_type', 'user', 'user_name', 'user_matricule', 'description', 'timestamp']