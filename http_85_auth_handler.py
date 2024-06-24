"""
HTTP Authentication Handler
"""
class AuthHandler:
    def __init__(self):
        self.auth = None
    
    def basic_auth(self, username: str, password: str):
        import requests
        self.auth = (username, password)
        return self
    
    def bearer_token(self, token: str):
        self.token = token
        return self
    
    def api_key(self, key: str, header_name: str = "X-API-Key"):
        self.api_key = key
        self.api_key_header = header_name
        return self
    
    def get_headers(self):
        headers = {}
        if hasattr(self, "token"):
            headers["Authorization"] = f"Bearer {self.token}"
        if hasattr(self, "api_key"):
            headers[self.api_key_header] = self.api_key
        return headers
