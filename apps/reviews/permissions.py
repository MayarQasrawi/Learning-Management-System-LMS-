from rest_framework import viewsets, permissions, status
from rest_framework.response import Response

class CanReviewCourse(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        if request.user.role == 'admin':
            return True
        
        # Only students can create reviews
        if request.method == 'POST':
            return request.user.role == 'student'
        
        return True  # Anyone can view reviews
    
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        
        # Students can only edit/delete their own reviews
        if request.method in ['PUT', 'PATCH', 'DELETE']:
            return obj.student == request.user
        
        return True