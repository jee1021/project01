from rest_framework import serializers
from apps.comment_for_church_camp.users.models import Signup


class SignUpSerializer(serializers.Serializer):
    class Meta:
        model = Signup
        fields = ['name', 'ministry', 'phone_number', 'email', 'created_at', 'password', 'password2']

class UserSignUpSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=10, unique=True, blank=False)
    ministry = serializers.CharField(max_length=100, blank=False, unique=True)
    phone_number = serializers.CharField(max_length=20, blank=False, unique=True)
    email = serializers.EmailField()
    created_at = serializers.DateTimeField(auto_now_add=True)
    password = serializers.CharField(max_length=12)
    password2 = serializers.CharField(max_length=12)

