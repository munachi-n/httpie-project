"""
HTTP Multipart Uploader
"""
class MultipartUploader:
    def __init__(self, client):
        self.client = client
    
    def upload_file(self, url: str, file_path: str, field_name: str = "file"):
        with open(file_path, "rb") as f:
            files = {field_name: f}
            return self.client.post(url, files=files)
    
    def upload_multiple(self, url: str, file_paths: list, field_name: str = "files"):
        files = [(field_name, (open(fp, "rb"))) for fp in file_paths]
        return self.client.post(url, files=files)
