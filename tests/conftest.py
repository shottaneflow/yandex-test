import pytest
from client.client import YandexDiskClient
import allure
import os
from data.contains import BASE_URL, TEST_FOLDER_PREFIX
import uuid
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)


@pytest.fixture(scope="session")
def client():
    token = os.getenv("OAUTH_TOKEN")
    client = YandexDiskClient(base_url=BASE_URL, token=token)
    yield client
    client.close()


@pytest.fixture
def unique_folder_path() -> str:
    """Возвращает уникальный путь к папке вида disk:/test_autofolder_<uuid>."""
    uid = uuid.uuid4().hex[:8]
    return f"{TEST_FOLDER_PREFIX}{uid}"


@pytest.fixture
def created_folder(client : YandexDiskClient,unique_folder_path):
    """
    Создаёт папку перед тестом и гарантирует её удаление после.
    Возвращает путь к созданной папке.
    """
    with allure.step(f"[Setup] Создаём папку: {unique_folder_path}"):
        response = client.resources.create_folder(unique_folder_path)
        assert response.status_code == 201, (
            f"Не удалось создать папку для теста: {response.status_code} {response.text}"
        )

    yield unique_folder_path

    with allure.step(f"[Teardown] Удаляем папку: {unique_folder_path}"):
        client.resources.delete(unique_folder_path, permanently=True)
