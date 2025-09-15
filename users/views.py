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
from rest_framework.decorators import api_view, permission_classes
from django.core.mail import send_mail
from rest_framework import viewsets, filters

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['matricule', 'name', 'email', 'role', 'phone_number'] 

    def get_permissions(self):
        if self.action in ["create", "destroy"]:
            return [IsAuthenticated(), IsAdmin()]
        if self.action in ["update", "partial_update"]:
            return [IsAuthenticated()]  
        return [IsAuthenticated()]
    
    def get_queryset(self):
        role = self.request.query_params.get("role")
        user = self.request.user
        if user.role in ["DRIVER", "EMPLOYEE"] and not user.is_superuser:
            qs = User.objects.filter(pk=user.pk)
        else:
            qs = User.objects.all()
        if role:
            qs = qs.filter(role=role)
        return qs
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    def get_permissions(self):
        if self.request.method == "POST" and self.request.user.is_authenticated:
            return [IsAdmin()]
        return [AllowAny()]  

    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer  
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        matricule = serializer.validated_data["matricule"]
        password = serializer.validated_data["password"]

    
        try:
            user = User.objects.get(matricule=matricule)
        except User.DoesNotExist:
            return Response({"error": "Invalid matricule or password"}, status=400)

        if not user.check_password(password):  
            return Response({"error": "Invalid matricule or password"}, status=400)

        refresh = RefreshToken.for_user(user)
        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": UserSerializer(user).data
        })

class ProfileView(generics.RetrieveUpdateAPIView):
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
    
    serializer_class = EmergencyContactSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == "DRIVER":
            return EmergencyContact.objects.filter(driver=user)
        return EmergencyContact.objects.all()  

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            
            permission_classes = [IsAuthenticated, (IsAdmin | IsDriver)]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    

@api_view(["POST"])
@permission_classes([AllowAny])
def password_reset(request):
    email_or_phone = request.data.get("emailOrPhone")
    if not email_or_phone:
        return Response({"error": "Email or phone required"}, status=400)

    try:
        user = User.objects.filter(email=email_or_phone).first() or \
               User.objects.filter(phone=email_or_phone).first()
        if not user:
            return Response({"error": "User not found"}, status=404)

        
        reset_link = f"https://yourfrontend.com/reset-password?user={user.id}&token=XYZ"

        
        send_mail(
            'Reset Password',
            f'Click here to reset your password: {reset_link}',
            'from@example.com',
            [user.email],
        )
        return Response({"message": "Reset link sent"})
    except Exception as e:
        return Response({"error": str(e)}, status=500)