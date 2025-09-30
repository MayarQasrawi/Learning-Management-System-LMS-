from django.db import models
from django.conf import settings
from apps.common.models import TimeStampedModel


class Enrollment(TimeStampedModel):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="enrollments"
    )
    course = models.ForeignKey(
        "courses.Course", on_delete=models.CASCADE, related_name="enrollments"
    )

    class Meta:
        unique_together = ("student", "course")
        db_table = "enrollment"


    def __str__(self):
        return f"{self.student} enrolled in {self.course}"
