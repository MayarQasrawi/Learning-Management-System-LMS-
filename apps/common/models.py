from django.db import models

class TimeStampedModel(models.Model):
    """
    Abstract base class with created_at and updated_at fields.
    Reuse in all models that need timestamps.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True  
