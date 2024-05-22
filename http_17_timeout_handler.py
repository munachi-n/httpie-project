"""
HTTP Timeout Handler
"""
from requests import Timeout, ConnectTimeout

class TimeoutHandler:
    def __init__(self, connect_timeout: int = 5, read_timeout: int = 30):
        self.connect_timeout = connect_timeout
        self.read_timeout = read_timeout
    
    def get_timeout(self):
        return (self.connect_timeout, self.read_timeout)
    
    def with_timeout(self, timeout: tuple):
        return {"timeout": timeout}
