from django.db import models
from apps.common.models import TimeStampedModel


class Lesson(TimeStampedModel):
    
    course = models.ForeignKey(
        "courses.Course", on_delete=models.CASCADE, related_name="lessons"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(blank=True)
    
    video_file = models.FileField(upload_to="lessons/videos/", null=True, blank=True)
    video_title = models.CharField(max_length=200, blank=True)
    
    document_file = models.FileField(upload_to="lessons/documents/", blank=True, null=True)
    document_title = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["order"]
        db_table = "lesson"
     
        constraints = [
        models.UniqueConstraint(fields=["course", "order"], name="unique_lesson_order_per_course")
        ]


    def __str__(self):
        return f"{self.course.title} - {self.title}"
    
    @property
    def has_document(self):
        """Check if lesson has a document attached"""
        return bool(self.document_file)
    
 