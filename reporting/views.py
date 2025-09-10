from rest_framework import viewsets, generics, filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Count, Avg
from .models import Feedback, OptimizationResult, ActionLog
from .serializers import FeedbackSerializer, OptimizationResultSerializer, ActionLogSerializer
from users.permissions import IsAdmin, IsEmployee
from scheduling.models import Reservation, AttendanceLog
from buses.models import Maintenance, Bus
from django_filters.rest_framework import DjangoFilterBackend
from datetime import datetime, timedelta
from django.db.models import Sum, Avg


# ✅ Feedback (employés peuvent créer, admin peut lire tout)
class FeedbackViewSet(viewsets.ModelViewSet):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "EMPLOYEE":
            return Feedback.objects.filter(emp=user)
        return Feedback.objects.all()

    def perform_create(self, serializer):
        feedback = serializer.save(emp=self.request.user)
        # Log automatique
        from .models import ActionLog
        ActionLog.objects.create(
            action_type="CREATE_FEEDBACK",
            user=self.request.user,
            description=f"Feedback créé pour la réservation {feedback.reservation.matricule} par {self.request.user.matricule}"
        )

# ✅ Optimization Results (consulté seulement par admin)
class OptimizationResultViewSet(viewsets.ModelViewSet):
    queryset = OptimizationResult.objects.all()
    serializer_class = OptimizationResultSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

# ✅ Summary reporting
class ReportingSummaryView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request, *args, **kwargs):
        # Réservations et présences
        total_reservations = Reservation.objects.count()
        total_attendance = AttendanceLog.objects.filter(status="PRESENT").count()
        total_absences = AttendanceLog.objects.filter(status="ABSENT").count()
        
        # Feedback
        total_feedback = Feedback.objects.count()
        avg_rating = Feedback.objects.aggregate(Avg("rating"))["rating__avg"] or 0

        # Buses
        total_buses = Bus.objects.count()
        buses_in_maintenance = Maintenance.objects.count()
        buses_in_use = Reservation.objects.values('assignment__bus').distinct().count()

        # Optimisation
        total_savings = OptimizationResult.objects.aggregate(total_savings=Sum("savings"))["total_savings"] or 0
        avg_cost = OptimizationResult.objects.aggregate(avg_cost=Avg("total_cost"))["avg_cost"] or 0

        # Planification semaine/mois
        today = datetime.today()
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)
        monthly_reservations = Reservation.objects.filter(date__month=today.month).count()
        weekly_reservations = Reservation.objects.filter(date__range=[week_start, week_end]).count()

        return Response({
            "total_reservations": total_reservations,
            "weekly_reservations": weekly_reservations,
            "monthly_reservations": monthly_reservations,
            "total_attendance": total_attendance,
            "total_absences": total_absences,
            "total_feedback": total_feedback,
            "average_feedback_rating": round(avg_rating, 2),
            "total_buses": total_buses,
            "buses_in_use": buses_in_use,
            "buses_in_maintenance": buses_in_maintenance,
            "total_savings": total_savings,
            "average_cost": avg_cost
        })
    

class ActionLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Permet à l'admin de voir tous les logs avec filtres par user, type, date.
    """
    queryset = ActionLog.objects.all()
    serializer_class = ActionLogSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['action_type', 'user__matricule', 'user__role']
    search_fields = ['description']
    ordering_fields = ['timestamp']
    ordering = ['-timestamp']