from rest_framework.permissions import BasePermission, SAFE_METHODS

from apps.enrollments.models import Enrollment



class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.is_admin



class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.created_by == request.user or request.user.is_admin


class IsInstructorOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['instructor', 'admin']


class IsEnrolledStudent(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        return Enrollment.objects.filter(student=request.user, course=obj.course).exists()
