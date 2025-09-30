from rest_framework.permissions import BasePermission


class ProgressPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        if request.user.role == 'admin':
            return True
        
        return request.user.role in ['student', 'instructor']