from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Bus, Maintenance
from .serializers import BusSerializer, MaintenanceSerializer
from users.permissions import IsAdmin, IsDriver
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

class BusViewSet(viewsets.ModelViewSet):
    queryset = Bus.objects.all()
    serializer_class = BusSerializer
    lookup_field = "matricule"
    filter_backends = [filters.SearchFilter,DjangoFilterBackend]
    filterset_fields = ["status", "driver"]
    search_fields = ["matricule", "reg_number"]
    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == "DRIVER":
            return Bus.objects.filter(driver=user)
        return Bus.objects.all()



class MaintenanceViewSet(viewsets.ModelViewSet):
    queryset = Maintenance.objects.all()
    serializer_class = MaintenanceSerializer

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]