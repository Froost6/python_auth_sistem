from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .permissions import IsAuthenticatedCustom

from .models import User, AuthToken
from .serializers import RegisterSerializers, LoginSerializers


class ProfileView(APIView):
    permission_classes = [IsAuthenticatedCustom]

    def get(self, request):
        user = request.user
        data = {
            "first_name": user.first_name,
            "last_name": user.last_name,
            "patronomic": user.patronomic,
            "email": user.email,
        }
        return Response(data)

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializers(data = request.data)
        serializer.is_valid(raise_exception=True)

        user = User(
            first_name = serializer.validated_data['first_name'],
            last_name = serializer.validated_data['last_name'],
            patronomic = serializer.validated_data.get('patronomic',''),
            email = serializer.validated_data['email'],
        )
        user.set_password(serializer.validated_data['password'])
        user.save()

        return Response({"message":"Пользователь зарегистрирован"}, status=201)

class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            user = User.objects.get(email=serializer.validated_data['email'])
        except User.DoesNotExist:
            return Response({'error':"Пользователь не существует"}, status=400)
        
        if not user.is_active:
            return Response({'error':'Пользователь удален'}, status=403)
        
        if not user.check_password(serializer.validated_data['password']):
            return Response({'error':'Неверные логин или пароль'}, status=400)
        
        token, _ =AuthToken.objects.get_or_create(
            user = user,
            defaults={'key': AuthToken.generate()}
        )

        return Response({"token":token.key})
    
class LogoutView(APIView):
    def post(self, request):
        token_key = request.headers.get('Authorization')
        if not token_key:
            return Response(status=401)
        
        token_key = token_key.replace('Token', '')

        AuthToken.objects.filter(key = token_key).delete()
        return Response({"message":"Вы вышли из системы"})
