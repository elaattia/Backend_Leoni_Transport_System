from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import BusViewSet, MaintenanceViewSet

router = DefaultRouter()
router.register(r'buses', BusViewSet, basename='bus')
router.register(r'maintenance', MaintenanceViewSet, basename='maintenance')

urlpatterns = [
    path('', include(router.urls)),
]