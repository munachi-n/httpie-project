"""
HTTP Request/Response Logger
"""
import logging

logger = logging.getLogger(__name__)

class HTTPLogger:
    @staticmethod
    def log_request(method: str, url: str, **kwargs):
        logger.info(f"Request: {method} {url}")
        if "headers" in kwargs:
            logger.debug(f"Headers: {kwargs['headers']}")
    
    @staticmethod
    def log_response(response):
        logger.info(f"Response: {response.status_code} {response.url}")
        logger.debug(f"Body: {response.text[:500]}")
    
    @staticmethod
    def log_error(error):
        logger.error(f"HTTP Error: {str(error)}")
