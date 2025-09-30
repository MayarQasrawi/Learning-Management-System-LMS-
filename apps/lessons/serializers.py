from rest_framework import serializers
from .models import Lesson

class LessonSerializer(serializers.ModelSerializer):
    course_title = serializers.CharField(source='course.title', read_only=True)
    
    class Meta:
        model = Lesson
        fields = [
            'id', 'title', 'description', 'order', 
            'video_file', 'video_title',
            'document_file', 'document_title',
            'course_title'
        ]
        read_only_fields = ['course_title', 'created_at', 'updated_at','order']
    
    def validate_video_file(self, value):
        """Validate video file type and size"""
        if value:
            # Check file size (e.g., max 100MB)
            if value.size > 100 * 1024 * 1024:
                raise serializers.ValidationError("Video file size cannot exceed 100MB")
            
            # Check file extension
            allowed_video_types = ['.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
            file_extension = value.name.lower().split('.')[-1]
            if f".{file_extension}" not in allowed_video_types:
                raise serializers.ValidationError(
                    f"Video file type not supported. Allowed: {', '.join(allowed_video_types)}"
                )
        return value
    
    def validate_document_file(self, value):
        """Validate document file type and size"""
        if value:
            # Check file size (e.g., max 10MB)
            if value.size > 10 * 1024 * 1024:
                raise serializers.ValidationError("Document file size cannot exceed 10MB")
            
            # Check file extension
            allowed_doc_types = ['.pdf', '.doc', '.docx', '.ppt', '.pptx', '.txt']
            file_extension = value.name.lower().split('.')[-1]
            if f".{file_extension}" not in allowed_doc_types:
                raise serializers.ValidationError(
                    f"Document file type not supported. Allowed: {', '.join(allowed_doc_types)}"
                )
        return value
    
    def validate_order(self, value):
        course = self.context["view"].kwargs.get("course_pk")
        qs = Lesson.objects.filter(course_id=course, order=value)
        if self.instance:  # exclude current lesson on update
            qs = qs.exclude(id=self.instance.id)
        if qs.exists():
            raise serializers.ValidationError(
                f"A lesson with order {value} already exists for this course."
            )
        return value

    

    


