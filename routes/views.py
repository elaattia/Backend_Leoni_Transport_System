from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Route, Stop, BusRouteAssignment
from .serializers import RouteSerializer, StopSerializer, BusRouteAssignmentSerializer
from users.permissions import IsAdmin  # Assure-toi que ce fichier permissions.py existe

class RouteViewSet(viewsets.ModelViewSet):
    queryset = Route.objects.all()
    serializer_class = RouteSerializer
    lookup_field = "matricule"

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]

class StopViewSet(viewsets.ModelViewSet):
    queryset = Stop.objects.all()
    serializer_class = StopSerializer
    lookup_field = "matricule"

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]

class BusRouteAssignmentViewSet(viewsets.ModelViewSet):
    queryset = BusRouteAssignment.objects.all()
    serializer_class = BusRouteAssignmentSerializer
    lookup_field = "matricule"

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]