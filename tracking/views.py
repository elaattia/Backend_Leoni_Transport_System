from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Tracking
from .serializers import TrackingSerializer
from users.permissions import IsDriver

class TrackingViewSet(viewsets.ModelViewSet):
    queryset = Tracking.objects.all().order_by("-timestamp")
    serializer_class = TrackingSerializer
    lookup_field = "matricule"

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            permission_classes = [IsAuthenticated, IsDriver]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    @action(detail=False, methods=["get"], url_path="latest/(?P<bus_matricule>[^/.]+)")
    def latest_tracking(self, request, bus_matricule=None):
        """
        Récupère la dernière position du bus spécifié
        accessible pour les employés et admins
        """
        latest = Tracking.objects.filter(bus__matricule=bus_matricule).order_by("-timestamp").first()
        if not latest:
            return Response({"detail": "Aucune donnée trouvée pour ce bus."}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(latest)
        return Response(serializer.data)
