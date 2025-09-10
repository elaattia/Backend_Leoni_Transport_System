from django.db import models
import uuid
from buses.models import Bus

class Route(models.Model):
    ROUTE_TYPE_CHOICES = ( ("fixed", "Fixed"), ("dynamic", "Dynamic"), )
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    distance = models.FloatField()
    est_time = models.IntegerField()  
    route_type = models.CharField(max_length=10, choices=ROUTE_TYPE_CHOICES, default="fixed")

    def __str__(self):
        return f"{self.name} ({self.route_type})"

class Stop(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name="stops")
    name = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    order = models.IntegerField()

    def __str__(self):
        return f"{self.name} - Route {self.route.name}"

    def estimated_arrival(self, speed_kmh=40):
        """
        ETA en minutes depuis le début de la route.
        """
        prev_stops = self.route.stops.filter(order__lt=self.order).order_by("order")
        total_distance = sum([s.distance_to_next() for s in prev_stops])
        return total_distance / speed_kmh * 60

    def distance_to_next(self):
        # Retourne la distance en km jusqu’au stop suivant (simplifié)
        next_stop = self.route.stops.filter(order=self.order + 1).first()
        if not next_stop:
            return 0
        # formule simplifiée : distance euclidienne
        dx = next_stop.latitude - self.latitude
        dy = next_stop.longitude - self.longitude
        return ((dx**2 + dy**2)**0.5) * 111  # approx km

class BusRouteAssignment(models.Model):
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    date_time = models.DateTimeField()

    def __str__(self):
        return f"{self.bus.matricule} assigned to {self.route.name} on {self.date_time}"