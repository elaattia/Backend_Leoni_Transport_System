from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Notification, Message
from .serializers import NotificationSerializer, MessageSerializer
from users.permissions import IsAdmin
from users.models import User
from django.db.models import Q
from rest_framework.response import Response
from rest_framework import status

class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all().order_by("-sent_at")
    serializer_class = NotificationSerializer

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            permission_classes = [IsAuthenticated, IsAdmin]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

class MessageViewSet(viewsets.ModelViewSet):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # L'utilisateur voit tous ses messages envoyés ou reçus
        return Message.objects.filter(
            Q(sender=self.request.user) | Q(receiver=self.request.user)
        ).order_by('-timestamp')

    def perform_create(self, serializer):
        if self.request.user.role == "EMPLOYEE":
            # Envoyer à tous les admins
            admins = User.objects.filter(Q(role="ADMIN") | Q(is_superuser=True))
            if not admins.exists():
                return Response({"error": "Aucun admin disponible"}, status=status.HTTP_400_BAD_REQUEST)

            messages = []
            for admin in admins:
                messages.append(Message(
                    sender=self.request.user,
                    receiver=admin,
                    content=serializer.validated_data['content']
                ))
            Message.objects.bulk_create(messages)
        else:
            serializer.save(sender=self.request.user)