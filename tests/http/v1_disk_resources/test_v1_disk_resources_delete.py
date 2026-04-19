import allure
import pytest
from client.client import YandexDiskClient
from http import HTTPStatus
from data.contains import NOT_FOUND_ERROR, UNAUTHORIZED_ERROR, FIELD_PATH_REQUIRED
from utils.assertions import assert_error_response


@allure.feature("Resources")
@allure.story("DELETE /v1/disk/resources Удаление ресурса")
class TestDeleteResource:

    @allure.title("Успешное удаление папки (permanently=True)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_folder_permanently(
        self, client: YandexDiskClient, created_folder: str
    ):
        with allure.step(f"Удаляем папку: {created_folder}"):
            response = client.resources.delete(created_folder, permanently=True)

        with allure.step("Проверяем статус 204"):
            assert response.status_code == HTTPStatus.NO_CONTENT, response.text

        with allure.step("Убеждаемся, что ресурс больше не существует"):
            check = client.resources.get_meta(created_folder)
            assert check.status_code == HTTPStatus.NOT_FOUND

    @allure.title("Удаление папки в корзину (permanently=False)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_folder_to_trash(
        self, client: YandexDiskClient, created_folder: str
    ):
        with allure.step(f"DELETE папку в корзину: {created_folder}"):
            response = client.resources.delete(created_folder, permanently=False)

        with allure.step("Проверяем статус 204"):
            assert response.status_code == 204, response.text

        with allure.step("[Teardown] Очищаем корзину"):
            client.trash.clear()

    @allure.title("Удаление несуществующего ресурса")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_nonexistent_resource(
        self, client: YandexDiskClient, created_folder: str
    ):
        with allure.step(f"Первое удаление: {created_folder}"):
            response = client.resources.delete(created_folder, permanently=True)

        with allure.step(f"Пробуем повторно удалить папку: {created_folder}"):
            response = client.resources.delete(created_folder, permanently=True)

        with allure.step("Проверяем статус 404"):
            assert response.status_code == HTTPStatus.NOT_FOUND, response.text

        assert_error_response(response, HTTPStatus.NOT_FOUND, **NOT_FOUND_ERROR)

    @allure.title("Удаление без авторизации")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_unauthorized(self):
        import requests

        with allure.step("DELETE без токена"):
            response = requests.delete(
                "https://cloud-api.yandex.net/v1/disk/resources",
                params={"path": "disk:/some_folder", "permanently": True},
            )

        assert_error_response(response, HTTPStatus.UNAUTHORIZED, **UNAUTHORIZED_ERROR)

    @allure.title("Удаление без параметра path")
    @allure.severity(allure.severity_level.MINOR)
    def test_delete_missing_path(self, client: YandexDiskClient):
        with allure.step("DELETE без параметра path"):
            response = client.resources.session.delete(
                f"{client.resources.base_url}/v1/disk/resources"
            )

        assert_error_response(response, HTTPStatus.BAD_REQUEST, **FIELD_PATH_REQUIRED)
