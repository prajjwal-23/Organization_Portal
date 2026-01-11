from rest_framework import permissions


class IsOrganization(permissions.BasePermission):
    """
    Permission class to allow access only to Organization users.
    """
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.user_type == 'organization'
        )


class IsMember(permissions.BasePermission):
    """
    Permission class to allow access only to Member users.
    """
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.user_type == 'member'
        )


class IsOwnerOrganization(permissions.BasePermission):
    """
    Permission class to ensure Organization can only access their own Members.
    Data isolation at object level.
    """
    def has_object_permission(self, request, view, obj):
        # obj is a Member instance
        return (
            request.user.is_authenticated and
            request.user.user_type == 'organization' and
            hasattr(request.user, 'organization') and
            obj.organization == request.user.organization
        )


class IsOwnerMember(permissions.BasePermission):
    """
    Permission class to ensure Member can only access their own profile.
    """
    def has_object_permission(self, request, view, obj):
        # obj is a Member instance
        return (
            request.user.is_authenticated and
            request.user.user_type == 'member' and
            hasattr(request.user, 'member') and
            obj == request.user.member
        )
