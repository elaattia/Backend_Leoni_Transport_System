from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import NotificationViewSet, MessageViewSet

router = DefaultRouter()
router.register(r'notifications', NotificationViewSet)
router.register(r'messages', MessageViewSet, basename='messages')

urlpatterns = [
    path('', include(router.urls)),
]
