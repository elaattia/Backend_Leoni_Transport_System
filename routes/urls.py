from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import RouteViewSet, StopViewSet, BusRouteAssignmentViewSet

router = DefaultRouter()
router.register(r'routes', RouteViewSet)
router.register(r'stops', StopViewSet)
router.register(r'assignments', BusRouteAssignmentViewSet, basename='assignment')


urlpatterns = [
    path('', include(router.urls)),
]