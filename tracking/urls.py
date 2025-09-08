from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import TrackingViewSet

router = DefaultRouter()
router.register(r'tracking', TrackingViewSet, basename='tracking')

urlpatterns = [
    path('', include(router.urls)),
]
