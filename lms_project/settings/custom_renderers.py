from rest_framework.renderers import JSONRenderer

class ApiRenderer(JSONRenderer):
    def render(self, data, accepted_media_type=None, renderer_context=None):
        status_code = renderer_context['response'].status_code

        if 200 <= status_code < 300:
            if isinstance(data, dict):
                message = data.get("message", "Request successful")
                data_content = data.get("data", data)
            else:
                message = "Request successful"
                data_content = data

            response_data = {
                "status": "success",
                "message": message,
                "statusCode": status_code,
                "data": data_content,
            }
        else:
            response_data = data

        return super().render(response_data, accepted_media_type, renderer_context)
