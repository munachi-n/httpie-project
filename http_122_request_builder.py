"""
HTTP Request Builder
"""
from urllib.parse import urljoin

class RequestBuilder:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.method = "GET"
        self.headers = {}
        self.params = {}
        self.body = None
    
    def with_method(self, method: str):
        self.method = method
        return self
    
    def with_header(self, key: str, value: str):
        self.headers[key] = value
        return self
    
    def with_param(self, key: str, value: str):
        self.params[key] = value
        return self
    
    def with_body(self, data: dict):
        self.body = data
        return self
    
    def build(self):
        return {
            "method": self.method,
            "url": self.base_url,
            "headers": self.headers,
            "params": self.params,
            "body": self.body
        }
