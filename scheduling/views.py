from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Reservation, AttendanceLog,BusRouteAssignment,RouteRequest
from .serializers import ReservationSerializer, AttendanceLogSerializer,RouteRequestSerializer
from django.db.models import Count
from routes.models import Stop, BusRouteAssignment
from buses.models import Bus
from math import radians, sin, cos, sqrt, atan2
from rest_framework.response import Response
from users.permissions import IsAdmin, IsEmployee
from notifications.models import Notification
from notifications.serializers import NotificationSerializer

class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer
    permission_classes = [IsAuthenticated]

    def haversine_distance(self, lat1, lon1, lat2, lon2):
        R = 6371  
        dlat = radians(lat2 - lat1)
        dlon = radians(lon2 - lon1)
        a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))
        return R * c

    def create(self, request, *args, **kwargs):
        data = request.data.copy()

        if request.user.role == "EMPLOYEE":
            data["emp"] = str(request.user.matricule)

            origin_stop_id = data.get("origin_stop")
            dest_stop_id = data.get("destination_stop")
            date = data.get("date")

            if not origin_stop_id or not dest_stop_id or not date:
                return Response({"error": "Origine, destination et date requis"}, status=400)

            try:
                origin_stop = Stop.objects.get(matricule=origin_stop_id)
                dest_stop = Stop.objects.get(matricule=dest_stop_id)
            except Stop.DoesNotExist:
                return Response({"error": "Stop invalide"}, status=400)

            if origin_stop.route != dest_stop.route:
                return Response({"error": "Les stops ne sont pas sur la même route"}, status=400)

            route = origin_stop.route

            assignments = BusRouteAssignment.objects.filter(date_time=date, route=route).select_related('bus')

            if not assignments.exists():
                return Response({"error": "Aucune assignation disponible pour cette route à cette date"}, status=400)

            bus_options = []
            for assignment in assignments:
                reservations_count = Reservation.objects.filter(assignment=assignment, status="CONFIRMED").count()
                remaining_seats = assignment.bus.capacity - reservations_count
                if remaining_seats > 0:
                    bus_first_stop = assignment.route.stops.order_by('order').first()
                    distance = self.haversine_distance(
                        origin_stop.latitude, origin_stop.longitude,
                        bus_first_stop.latitude, bus_first_stop.longitude
                    )
                    bus_options.append({
                        "assignment": assignment,
                        "remaining_seats": remaining_seats,
                        "distance": distance
                    })

            if not bus_options:
                return Response({"error": "Tous les bus pour cette route sont complets"}, status=400)

            bus_options.sort(key=lambda x: (x["distance"], -x["remaining_seats"]))

            best_assignment = bus_options[0]["assignment"]
            data["assignment"] = str(best_assignment.matricule)

            recommended_assignments = [b["assignment"].matricule for b in bus_options[:3]]

        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        response_data = serializer.data
        response_data["recommended_assignments"] = recommended_assignments
        return Response(response_data, status=status.HTTP_201_CREATED)

class AttendanceLogViewSet(viewsets.ModelViewSet):
    queryset = AttendanceLog.objects.all()
    serializer_class = AttendanceLogSerializer
    permission_classes = [IsAuthenticated]



class RouteRequestViewSet(viewsets.ModelViewSet):
    queryset = RouteRequest.objects.all().order_by('-created_at')
    serializer_class = RouteRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "EMPLOYEE":
            return RouteRequest.objects.filter(employee=user).order_by('-created_at')
        elif user.role == "ADMIN":
            return RouteRequest.objects.all().order_by('-created_at')
        return RouteRequest.objects.none()

    def perform_create(self, serializer):
        instance = serializer.save(employee=self.request.user)
        Notification.objects.create(
            type="RESERVATION_REQUEST",
            message=f"Nouvelle demande de trajet de {self.request.user.name} sur la route {instance.route.name} {instance.date} {instance.time}",
            cible_role="ADMIN"
        )


    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated, IsAdmin])
    def respond(self, request, pk=None):
        req = self.get_object()
        action_type = request.data.get("action")
        response_text = request.data.get("response", "")

        if action_type == "accept":
            req.status = "ACCEPTED"
            req.admin_response = response_text
            req.save()
            Notification.objects.create(
                type="RESERVATION_RESPONSE",
                message=f"Votre demande de trajet a été acceptée pour la route {req.route.name} le {req.date} à {req.time}. {response_text}",
                user=req.employee,
                status="SENT"
            )
        elif action_type == "reject":
            req.status = "REJECTED"
            req.admin_response = response_text
            req.save()
            Notification.objects.create(
                type="RESERVATION_RESPONSE",
                message=f"Votre demande de trajet a été refusée pour la route {req.route.name} le {req.date} à {req.time}. {response_text}",
                user=req.employee,
                status="SENT"
            )
        else:
            return Response({"error": "Action non supportée"}, status=400)
        return Response({"status": req.status})