"""
Development settings
"""
from .base import *
from .database import DATABASES
from .auth import *
from .drf import *
from .logging import *

# Development overrides
DEBUG = True
ALLOWED_HOSTS = ["*"]


# Email in console (no SMTP needed in dev)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

