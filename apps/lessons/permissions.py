from rest_framework.permissions import BasePermission, SAFE_METHODS
from apps.enrollments.models import Enrollment


class IsInstructorOfCourseOrEnrolledStudent(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        if request.user.role == 'admin':
            return True
        
        course_id = view.kwargs.get('course_pk')  # Only course_pk for nested router
        
        if not course_id:  # Add safety check
            return False
        
        if request.user.role == 'instructor':
            from apps.courses.models import Course
            return Course.objects.filter(id=course_id, instructor=request.user).exists()
        
        # Students can only read
        if request.method in SAFE_METHODS:
            return Enrollment.objects.filter(student=request.user, course_id=course_id).exists()
        
        return False
    
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        
        if request.user.role == 'instructor':
            return obj.course.instructor == request.user
        
        # Students can only read if enrolled
        if request.method in SAFE_METHODS:
            return Enrollment.objects.filter(student=request.user, course=obj.course).exists()
        
        return False