from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, Organization, Member


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'user_type', 'first_name', 'last_name']
        read_only_fields = ['id']


class OrganizationSerializer(serializers.ModelSerializer):
    """Serializer for Organization model"""
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    
    class Meta:
        model = Organization
        fields = [
            'id', 'username', 'email', 'organization_name', 
            'contact_person', 'phone_number', 'address',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class MemberSerializer(serializers.ModelSerializer):
    """Serializer for Member model"""
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    organization_name = serializers.CharField(source='organization.organization_name', read_only=True)
    
    class Meta:
        model = Member
        fields = [
            'id', 'username', 'email', 'organization_name',
            'full_name', 'phone_number', 'address',
            'profile_picture', 'document',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'organization_name']


class MemberCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating new Members (Organization only)"""
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    email = serializers.EmailField(write_only=True)
    
    class Meta:
        model = Member
        fields = [
            'username', 'password', 'email',
            'full_name', 'phone_number', 'address'
        ]
    
    def create(self, validated_data):
        # Extract user data
        username = validated_data.pop('username')
        password = validated_data.pop('password')
        email = validated_data.pop('email')
        
        # Get organization from context
        organization = self.context['organization']
        
        # Create User
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            user_type='member'
        )
        
        # Create Member
        member = Member.objects.create(
            user=user,
            organization=organization,
            **validated_data
        )
        
        return member


class LoginSerializer(serializers.Serializer):
    """Serializer for user login"""
    username = serializers.CharField()
    password = serializers.CharField(style={'input_type': 'password'})
    
    def validate(self, data):
        username = data.get('username')
        password = data.get('password')
        
        if username and password:
            user = authenticate(username=username, password=password)
            if user:
                if not user.is_active:
                    raise serializers.ValidationError('User account is disabled.')
                data['user'] = user
            else:
                raise serializers.ValidationError('Unable to log in with provided credentials.')
        else:
            raise serializers.ValidationError('Must include "username" and "password".')
        
        return data
