from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Bus, Maintenance
from .serializers import BusSerializer, MaintenanceSerializer
from users.permissions import IsAdmin, IsDriver
from rest_framework import filters

class BusViewSet(viewsets.ModelViewSet):
    queryset = Bus.objects.all()
    serializer_class = BusSerializer
    lookup_field = "matricule"
    filter_backends = [filters.SearchFilter]
    search_fields = ['status', 'driver__matricule']
    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]


class MaintenanceViewSet(viewsets.ModelViewSet):
    queryset = Maintenance.objects.all()
    serializer_class = MaintenanceSerializer

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]