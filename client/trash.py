from client.base import BaseClient
import requests


class TrashClient(BaseClient):
    """Клиент для /v1/disk/trash/resources"""

    _BASE = "/v1/disk/trash/resources"

    def clear(self, path: str = None, **params) -> requests.Response:
        """DELETE /v1/disk/trash/resources очистить корзину"""
        p = {**params}
        if path:
            p["path"] = path
        return self.session.delete(self._url(self._BASE), params=p)
