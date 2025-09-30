
import logging
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import APIException, ValidationError

# Get the custom logger
logger = logging.getLogger('your_app')

def custom_exception_handler(exc, context):
    """
    Handles API exceptions, logs useful information, and returns a custom response format.
    """
    # Get the default DRF exception handler response
    response = exception_handler(exc, context)
    request = context['request']

    # Initialize generic error message and code
    error_message = "An unexpected server error occurred."
    
    # Log the full exception for 500 errors to help with debugging
    if response is None or response.status_code >= 500:
        logger.error(
            f"Unhandled exception during request: {request.method} {request.get_full_path()}",
            exc_info=True,  # This logs the full traceback
            extra={
                'request_user': str(request.user),
                'request_data': request.data,
            }
        )
    
    # Customize the response based on the exception type
    if response is not None:
        if isinstance(exc, ValidationError):
            error_message = "Validation failed."
            response.data = {
                "error": response.data,
                "message": error_message
            }
        elif isinstance(exc, APIException):
            error_message = exc.detail
            response.data = {
                "error": response.data,
                "message": error_message
            }
        else:
            # Reformat other handled exceptions
            response.data = {
                "error": response.data,
                "message": error_message
            }
    
    # Handle the case where DRF's handler returns None (e.g., non-API exceptions)
    else:
        response = Response(
            {
                "status": "error",
                "message": error_message,
                "statusCode": status.HTTP_500_INTERNAL_SERVER_ERROR,
                "error": {}
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
        
    return response
