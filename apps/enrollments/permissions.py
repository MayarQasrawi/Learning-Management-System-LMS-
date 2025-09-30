from rest_framework.permissions import BasePermission


class EnrollmentPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        if request.user.role == 'admin':
            return True
        
        # List enrollments
        if view.action == 'list':
            # Students see their own, instructors see their course enrollments
            return request.user.role in ['student', 'instructor']
        
        # Enroll action - only students
        if view.action == 'enroll':
            return request.user.role == 'student'
        
        return False