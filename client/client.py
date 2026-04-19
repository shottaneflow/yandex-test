from client.resources import ResourcesClient
from client.trash import TrashClient
import requests


class YandexDiskClient:
    def __init__(self, base_url: str, token: str):
        self._session = requests.Session()
        self._session.headers.update({"Authorization": f"OAuth {token}"})
        self.resources = ResourcesClient(base_url, self._session)
        self.trash = TrashClient(base_url, self._session)

    def close(self):
        """Закрыть общую сессию"""
        self._session.close()
