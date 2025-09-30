from django.db import models
from apps.common.models import TimeStampedModel


class Progress(TimeStampedModel):
    enrollment = models.ForeignKey(
        "enrollments.Enrollment", on_delete=models.CASCADE, related_name="progress"
    )
    lesson = models.ForeignKey(
        "lessons.Lesson", on_delete=models.CASCADE, related_name="progress"
    )
    completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ("enrollment", "lesson")
        db_table = "progress"


    def __str__(self):
        return f"{self.enrollment.student} - {self.lesson.title} - {'Done' if self.completed else 'Pending'}"
