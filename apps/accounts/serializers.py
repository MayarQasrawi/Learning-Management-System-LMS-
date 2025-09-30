# serializers.py
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from .models import User, Profile


class BaseUserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm']

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Passwords do not match")
        return attrs

    def create_user(self, role):
        validated_data = self.validated_data.copy()
        validated_data.pop('password_confirm')
        validated_data.pop('role', None)  # <-- prevent duplicate role
        user = User.objects.create_user(**validated_data, role=role)
        Profile.objects.create(user=user)
        return user
    

class StudentRegistrationSerializer(BaseUserRegistrationSerializer):
    def create(self, validated_data):
        return self.create_user(role='student')
    

class AdminCreateUserSerializer(BaseUserRegistrationSerializer):
    role = serializers.ChoiceField(choices=[('admin','Admin'),('instructor','Instructor')])

    class Meta(BaseUserRegistrationSerializer.Meta):
        fields = BaseUserRegistrationSerializer.Meta.fields + ['role']

    def create(self, validated_data):
        role = validated_data.get('role')
        return self.create_user(role=role)
    

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "email", "username", "date_joined","role")
        read_only_fields = ("id", "date_joined","role")


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ("bio", "phone", "avatar")


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        print("attrs:", attrs)
        data = super().validate(attrs)
        print("self.user:", getattr(self, 'user', None))
        
        # Add custom claims if needed
        refresh = self.get_token(self.user)
        data['refresh'] = str(refresh)
        data['access'] = str(refresh.access_token)
        
        # Add user info
        data['user'] = {
            'id': self.user.id,
            'username': self.user.username,
            'email': self.user.email,
        }
        
        return data


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        self.token = attrs["refresh"]
        return attrs

    def save(self, **kwargs):
        try:
            RefreshToken(self.token).blacklist()
        except TokenError:
            # Directly raise ValidationError instead of using self.fail()
            raise serializers.ValidationError("Token is invalid or expired")