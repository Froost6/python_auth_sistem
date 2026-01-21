from rest_framework import serializers
from django.contrib.auth import get_user_model
User = get_user_model()

class RegisterSerializers(serializers.Serializer):
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    patronomic = serializers.CharField(required = False, allow_blank = True)
    email = serializers.EmailField()
    password = serializers.CharField(write_only = True)
    password_confirm = serializers.CharField(write_only = True)

    def validate(self, data):
        if data['password']!= data["password_confirm"]:
            raise serializers.ValidationError("Пароли не совпадают")
        return data

class LoginSerializers(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

