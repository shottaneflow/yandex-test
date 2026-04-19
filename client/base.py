import requests


class BaseClient:
    def __init__(self, base_url: str, session : requests.Session):
        self.base_url = base_url
        self.session = session
        

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"
