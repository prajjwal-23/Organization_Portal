from rest_framework import viewsets, status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.contrib.auth import login, logout

from .models import User, Organization, Member
from .serializers import (
    UserSerializer, OrganizationSerializer, MemberSerializer,
    MemberCreateSerializer, LoginSerializer
)
from .permissions import IsOrganization, IsMember, IsOwnerOrganization, IsOwnerMember


@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """
    Login endpoint for both Organization and Member users.
    Returns authentication token and user information.
    """
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        
        # Get or create token
        token, created = Token.objects.get_or_create(user=user)
        
        # Prepare response data
        response_data = {
            'token': token.key,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'user_type': user.user_type,
            }
        }
        
        # Add profile data based on user type
        if user.user_type == 'organization' and hasattr(user, 'organization'):
            response_data['profile'] = OrganizationSerializer(user.organization).data
        elif user.user_type == 'member' and hasattr(user, 'member'):
            response_data['profile'] = MemberSerializer(user.member).data
        
        return Response(response_data, status=status.HTTP_200_OK)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    """
    Logout endpoint - deletes the user's authentication token.
    """
    try:
        request.user.auth_token.delete()
        return Response({'message': 'Successfully logged out.'}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class OrganizationProfileView(generics.RetrieveUpdateAPIView):
    """
    GET/PUT endpoint for Organization to view and update their own profile.
    """
    serializer_class = OrganizationSerializer
    permission_classes = [IsAuthenticated, IsOrganization]
    
    def get_object(self):
        return self.request.user.organization


class OrganizationMemberViewSet(viewsets.ModelViewSet):
    """
    CRUD endpoints for Organization to manage their Members.
    Data isolation: Organization can only see their own Members.
    """
    serializer_class = MemberSerializer
    permission_classes = [IsAuthenticated, IsOrganization]
    parser_classes = [MultiPartParser, FormParser]
    
    def get_queryset(self):
        # Data isolation: Only return Members belonging to this Organization
        return Member.objects.filter(organization=self.request.user.organization)
    
    def get_serializer_class(self):
        if self.action == 'create':
            return MemberCreateSerializer
        return MemberSerializer
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        if hasattr(self.request.user, 'organization'):
            context['organization'] = self.request.user.organization
        return context
    
    def perform_create(self, serializer):
        serializer.save()


class MemberProfileView(generics.RetrieveUpdateAPIView):
    """
    GET/PUT endpoint for Member to view and update their own profile.
    """
    serializer_class = MemberSerializer
    permission_classes = [IsAuthenticated, IsMember]
    parser_classes = [JSONParser, MultiPartParser, FormParser]
    
    def get_object(self):
        # Data isolation: Member can only access their own profile
        return self.request.user.member


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsMember])
def member_file_upload(request):
    """
    POST endpoint for Member to upload files (profile picture or document).
    """
    member = request.user.member
    
    if 'profile_picture' in request.FILES:
        member.profile_picture = request.FILES['profile_picture']
    
    if 'document' in request.FILES:
        member.document = request.FILES['document']
    
    member.save()
    
    serializer = MemberSerializer(member)
    return Response(serializer.data, status=status.HTTP_200_OK)
