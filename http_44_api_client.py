"""
REST API Client
"""
class APIClient:
    def __init__(self, base_url: str, api_key: str = None):
        self.base_url = base_url
        self.api_key = api_key
        self.client = None
    
    def set_client(self, client):
        self.client = client
    
    def get(self, endpoint: str, **kwargs):
        return self.client.get(f"{self.base_url}{endpoint}", **kwargs)
    
    def post(self, endpoint: str, **kwargs):
        return self.client.post(f"{self.base_url}{endpoint}", **kwargs)
    
    def put(self, endpoint: str, **kwargs):
        return self.client.put(f"{self.base_url}{endpoint}", **kwargs)
    
    def delete(self, endpoint: str, **kwargs):
        return self.client.delete(f"{self.base_url}{endpoint}", **kwargs)
