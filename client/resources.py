from client.base import BaseClient
import requests


class ResourcesClient(BaseClient):
    """Клиент для /v1/disk/resources работа с файлами и папками."""

    _BASE = "/v1/disk/resources"

    def create_folder(self, path: str, **params) -> requests.Response:
        """PUT /v1/disk/resources создать папку."""
        return self.session.put(self._url(self._BASE), params={"path": path, **params})

    def delete(
        self, path: str, permanently: bool = True, **params
    ) -> requests.Response:
        """DELETE /v1/disk/resources удалить файл или папку."""
        return self.session.delete(
            self._url(self._BASE),
            params={"path": path, "permanently": permanently, **params},
        )

    def get_meta(self, path: str, **params) -> requests.Response:
        """GET /v1/disk/resources получить метаинформацию о ресурсе."""
        return self.session.get(self._url(self._BASE), params={"path": path, **params})

    def upload_by_url(self, path: str, url: str, **params) -> requests.Response:
        """POST /v1/disk/resources/upload загрузить файл по внешнему URL."""
        return self.session.post(
            self._url(f"{self._BASE}/upload"),
            params={"path": path, "url": url, **params},
        )
