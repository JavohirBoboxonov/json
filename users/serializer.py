from rest_framework import serializers, status
from rest_framework.exceptions import ValidationError
from django.contrib.auth import authenticate
from .models import *

class SignUpSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True, required=True)
    confirm_password = serializers.CharField(write_only = True, required=True)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'phone' ,'password', 'confirm_password']

    def validate(self, data):
        username = data.get('username')
        email = data.get('email')
        phone = data.get('phone')
        password = data.get('password')
        confirm_password = data.get('confirm_password')

        if password != confirm_password:
            raise ValidationError({'error': 'Passwords do not match'})
        if len(password) < 3:
            raise ValidationError({'error': 'Parol 3 ta belgidan kam bo`lmasligi kerak'})
        if len(password) > 30:
            raise ValidationError({'error': 'Parol 30 ta belgidan ko`p bo`lmasligi kerak'})

        if not password or not confirm_password:
            raise ValidationError({'error': 'Passwords do not match'})

        if CustomUser.objects.filter(username=username).exists():
            raise ValidationError({'error': 'Username already exists'})

        if not username:
            raise ValidationError({'error': 'Username is required'})

        if len(username) < 5:
            raise ValidationError({'error': 'Username is too short'})

        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError({'error': 'Email already exists'})

        if not email:
            raise ValidationError({'error': 'Email is required'})

        if not phone:
            raise ValidationError({'error': 'Phone is required'})
        try:
            if not type(phone):
                raise ValidationError({'error': 'Phone number must be Integer'})
        except ValueError:
            raise ValidationError({'error': 'Phone number must be integer'})

        if len(phone) != 9:
            raise ValidationError({'error': 'Phone number must be 9-digit number'})

        return data

    def create(self, validated_data):
        validated_data.pop('confirm_password', None)
        user = CustomUser.objects.create_user(
            **validated_data
        )
        return user

class SignInSerializer(serializers.ModelSerializer):
    username = serializers.CharField(write_only=True, required=True)
    password = serializers.CharField(write_only=True, required=True)
    class Meta:
        model = CustomUser
        fields = ['username', 'password']


    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise ValidationError({'error': 'Username does not exist'})
        else:
            raise ValidationError({'error': 'Password is required'})
        data["user"] = user
        return data