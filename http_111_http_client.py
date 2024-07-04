"""
HTTP Client using requests
"""
import requests
from typing import Dict, Optional

class HTTPClient:
    def __init__(self, base_url: str = "", headers: Dict = None):
        self.base_url = base_url
        self.session = requests.Session()
        if headers:
            self.session.headers.update(headers)
    
    def get(self, url: str, params: Dict = None):
        return self.session.get(f"{self.base_url}{url}", params=params)
    
    def post(self, url: str, data: Dict = None, json: Dict = None):
        return self.session.post(f"{self.base_url}{url}", data=data, json=json)
    
    def put(self, url: str, data: Dict = None, json: Dict = None):
        return self.session.put(f"{self.base_url}{url}", data=data, json=json)
    
    def delete(self, url: str):
        return self.session.delete(f"{self.base_url}{url}")
    
    def patch(self, url: str, data: Dict = None, json: Dict = None):
        return self.session.patch(f"{self.base_url}{url}", data=data, json=json)
