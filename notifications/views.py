from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from .models import Notification, Message
from .serializers import NotificationSerializer, MessageSerializer
from users.permissions import IsAdmin
from users.models import User
from django.db.models import Q
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db import models

class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all().order_by("-sent_at")
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Notification.objects.filter(
            Q(user=user) |  
            Q(cible_role=user.role) |
            Q(cible_role='ALL')
        ).order_by('-sent_at')

    def create(self, request, *args, **kwargs):
        data = request.data
        cible_role = data.get("cible_role")
        notif_type = data.get("type")
        message = data.get("message")
        created_objs = []

        if cible_role:
            notif = Notification.objects.create(
                type=notif_type,
                message=message,
                cible_role=cible_role,
                status="SENT"
            )
            serializer = self.get_serializer(notif)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return super().create(request, *args, **kwargs)


    @action(detail=True, methods=['patch'])
    def mark_read(self, request, pk=None):
        notif = self.get_object()
        notif.viewed_by.add(request.user)
        notif.status = "READ"
        notif.save()
        return Response({'detail': 'Notification marquée comme lue.'})

class MessageViewSet(viewsets.ModelViewSet):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        
        return Message.objects.filter(
            Q(sender=self.request.user) | Q(receiver=self.request.user)
        ).order_by('-timestamp')

    def perform_create(self, serializer):
        if self.request.user.role == "EMPLOYEE":
            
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