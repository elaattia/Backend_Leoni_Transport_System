from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import ReservationViewSet, AttendanceLogViewSet

router = DefaultRouter()
router.register(r'reservations', ReservationViewSet)
router.register(r'attendance', AttendanceLogViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
