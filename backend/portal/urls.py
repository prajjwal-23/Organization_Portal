from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for viewsets
router = DefaultRouter()
router.register(r'organization/members', views.OrganizationMemberViewSet, basename='organization-members')

urlpatterns = [
    # Authentication endpoints
    path('auth/login/', views.login_view, name='login'),
    path('auth/logout/', views.logout_view, name='logout'),
    
    # Organization endpoints
    path('organization/profile/', views.OrganizationProfileView.as_view(), name='organization-profile'),
    
    # Member endpoints
    path('member/profile/', views.MemberProfileView.as_view(), name='member-profile'),
    path('member/upload/', views.member_file_upload, name='member-upload'),
    
    # Include router URLs
    path('', include(router.urls)),
]
