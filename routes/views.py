from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Route, Stop, BusRouteAssignment
from .serializers import RouteSerializer, StopSerializer, BusRouteAssignmentSerializer
from users.permissions import IsAdmin  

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

    def get_queryset(self):
        qs = Stop.objects.all()
        route_id = self.request.query_params.get("route")
        if route_id:
            qs = qs.filter(route__matricule=route_id)
        return qs

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]

class BusRouteAssignmentViewSet(viewsets.ModelViewSet):
    serializer_class = BusRouteAssignmentSerializer
    lookup_field = "matricule"

    def get_queryset(self):
        qs = BusRouteAssignment.objects.all()
        route = self.request.query_params.get("route")
        date_time = self.request.query_params.get("date_time")
        if route:
            qs = qs.filter(route__matricule=route)
        if date_time:
            qs = qs.filter(date_time=date_time)
        return qs

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]