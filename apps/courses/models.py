from django.db import models
from django.conf import settings
from apps.common.models import TimeStampedModel 


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, db_index=True)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta:
        db_table = "category"
    
    def __str__(self):
        return self.name


class Course(TimeStampedModel):
    LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    title = models.CharField(max_length=200, db_index=True)
    description = models.TextField()
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name="courses"
    )
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="courses"
    )


    def __str__(self):
        return self.title
    
    class Meta:
        db_table = "courses"
        ordering = ['created_at']


