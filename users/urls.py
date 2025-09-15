from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import  RegisterView, LoginView, ProfileView, LogoutView, EmergencyContactViewSet, password_reset, UserViewSet

router = DefaultRouter()
router.register(r'emergency-contacts', EmergencyContactViewSet, basename="emergencycontact")
router.register(r'users', UserViewSet, basename="user")
urlpatterns = [
    path('', include(router.urls)),
    
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path("password-reset/", password_reset, name="password_reset"),
]