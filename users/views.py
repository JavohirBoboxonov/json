from rest_framework.generics import GenericAPIView
from rest_framework_simplejwt.tokens import RefreshToken, Token
from rest_framework.response import Response
from rest_framework.permissions import *
from .serializer import *
from .models import *
# Create your views here.

class Register(GenericAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = SignInSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.save()
        token = RefreshToken.for_user(user)

        return Response({
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "password": user.password,
            },
            'refresh': str(token),
            'access': str(token.access_token),
        })
class Users(GenericAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = SignUpSerializer
    def get(self, request, *args, **kwargs):
        user = self.get_queryset()
        serializer = self.get_serializer(user, many=True)

        return Response({
            "user": serializer.data,
        })
class Login(GenericAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = SignInSerializer
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "Login Successful",
            "token": {
                'access': str(refresh.access_token),
                'refresh': str(refresh),
            }
        }, status=status.HTTP_200_OK)

class Logout(GenericAPIView):
    permission_classes = (IsAuthenticated,)
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data['refresh']
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({
                "detail": "Logout Successful",
            })
        except:
            return Response({
                "xatolik": "Xatolik yuz berdi"
            })