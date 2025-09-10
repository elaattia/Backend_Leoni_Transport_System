from rest_framework.views import APIView
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.hashers import make_password, check_password
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, EmergencyContact
from .serializers import UserSerializer, LoginSerializer, EmergencyContactSerializer
from rest_framework import viewsets
from users.permissions import IsAdmin, IsDriver

# ✅ Register
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    def get_permissions(self):
        # Seul l'admin peut créer d'autres utilisateurs
        if self.request.method == "POST" and self.request.user.is_authenticated:
            return [IsAdmin()]
        return [AllowAny()]  # Premier admin peut s'inscrire librement

    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

# ✅ Login
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer  
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        #email = serializer.validated_data["email"]
        matricule = serializer.validated_data["matricule"]
        password = serializer.validated_data["password"]

        #try:
        #    user = User.objects.get(email=email)
        #except User.DoesNotExist:
        #    return Response({"error": "Invalid email or password"}, status=400)

        #if not user.check_password(password):  # ✅ méthode du modèle
        #    return Response({"error": "Invalid email or password"}, status=400)

        #refresh = RefreshToken.for_user(user)
        #return Response({
        #    "refresh": str(refresh),
        #    "access": str(refresh.access_token),
        #    "user": UserSerializer(user).data
        #})
        try:
            user = User.objects.get(matricule=matricule)
        except User.DoesNotExist:
            return Response({"error": "Invalid matricule or password"}, status=400)

        if not user.check_password(password):  # ✅ vérifie le mot de passe hashé
            return Response({"error": "Invalid matricule or password"}, status=400)

        refresh = RefreshToken.for_user(user)
        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": UserSerializer(user).data
        })

# ✅ Profile
class ProfileView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message": "Successfully logged out"}, status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response({"error": "Invalid token"}, status=status.HTTP_400_BAD_REQUEST)
        

class EmergencyContactViewSet(viewsets.ModelViewSet):
    queryset = EmergencyContact.objects.all()
    serializer_class = EmergencyContactSerializer

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            # Seuls Admins et Drivers peuvent gérer leurs contacts d’urgence
            permission_classes = [IsAuthenticated, (IsAdmin | IsDriver)]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]