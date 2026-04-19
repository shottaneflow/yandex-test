import allure
from client.client import YandexDiskClient
from http import HTTPStatus
from data.contains import UNAUTHORIZED_ERROR, FIELD_PATH_REQUIRED
from utils.assertions import assert_link_response, assert_error_response


@allure.feature("Resources")
@allure.story("PUT /v1/disk/resources Создание папки")
class TestCreateFolder:

    @allure.title("Успешное создание папки")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_folder_success(
        self, client: YandexDiskClient, unique_folder_path: str
    ):
        with allure.step(
            f"Отправляем PUT-запрос для создания папки: {unique_folder_path}"
        ):
            response = client.resources.create_folder(unique_folder_path)

        body = assert_link_response(response, HTTPStatus.CREATED)

        with allure.step("Проверяем поля LinkResponse"):
            assert "disk" in body.href
            assert body.templated is False

        with allure.step("[Teardown] Удаляем созданную папку"):
            client.resources.delete(unique_folder_path, permanently=True)

    @allure.title("Создание папки без авторизации")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_folder_unauthorized(self, unique_folder_path: str):
        import requests

        with allure.step("Отправиляем запрос без заголовка авторизации"):
            response = requests.put(
                "https://cloud-api.yandex.net/v1/disk/resources",
                params={"path": unique_folder_path},
            )

        assert_error_response(response, HTTPStatus.UNAUTHORIZED, **UNAUTHORIZED_ERROR)

    @allure.title("Создание папки, которая уже существует")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_folder_already_exists(
        self, client: YandexDiskClient, created_folder: str
    ):
        with allure.step(f"Повторно создаём уже существующую папку: {created_folder}"):
            response = client.resources.create_folder(created_folder)

        assert_error_response(
            response,
            HTTPStatus.CONFLICT,
            error="DiskPathPointsToExistentDirectoryError",
            description=f'Specified path "{created_folder}" points to existent directory.',
            message=f'По указанному пути "{created_folder}" уже существует папка с таким именем.',
        )

    @allure.title("Создание папки без параметра path")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_folder_missing_path(self, client: YandexDiskClient):
        with allure.step("Отправляем PUT без параметра path"):
            response = client.resources.session.put(
                f"{client.resources.base_url}/v1/disk/resources"
            )

        assert_error_response(response, HTTPStatus.BAD_REQUEST, **FIELD_PATH_REQUIRED)
