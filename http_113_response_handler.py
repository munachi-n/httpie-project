"""
HTTP Response Handler
"""
class ResponseHandler:
    @staticmethod
    def handle(response):
        return {
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "body": response.text,
            "json": response.json() if response.headers.get("content-type", "").startswith("application/json") else None
        }
    
    @staticmethod
    def is_success(response):
        return 200 <= response.status_code < 300
    
    @staticmethod
    def is_client_error(response):
        return 400 <= response.status_code < 500
    
    @staticmethod
    def is_server_error(response):
        return 500 <= response.status_code < 600
