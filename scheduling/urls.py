from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import ReservationViewSet, AttendanceLogViewSet, RouteRequestViewSet

router = DefaultRouter()
router.register(r'reservations', ReservationViewSet)
router.register(r'attendance', AttendanceLogViewSet)
router.register(r'route-requests', RouteRequestViewSet, basename="routerequest")

urlpatterns = [
    path('', include(router.urls)),
]