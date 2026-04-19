import allure
from client.client import YandexDiskClient
from http import HTTPStatus
from data.contains import NOT_FOUND_ERROR, UNAUTHORIZED_ERROR
from utils.assertions import assert_resource_response, assert_error_response


@allure.feature("Resources")
@allure.story("GET /v1/disk/resources Метаинформация о ресурсе")
class TestGetMeta:

    @allure.title("Успешное получение метаинформации о папке")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_meta_folder_success(
        self, client: YandexDiskClient, created_folder: str
    ):
        with allure.step(f"GET метаинформация о папке: {created_folder}"):
            response = client.resources.get_meta(created_folder)

        body = assert_resource_response(
            response, expected_path=created_folder, expected_type="dir"
        )

        with allure.step("Проверяем имя ресурса"):
            assert body.name == created_folder.split("/")[-1]

    @allure.title("Получение метаинформации с фильтрацией полей (fields)")
    @allure.severity(allure.severity_level.MINOR)
    def test_get_meta_with_fields_filter(
        self, client: YandexDiskClient, created_folder: str
    ):
        with allure.step("GET с параметром fields=name,type"):
            response = client.resources.get_meta(created_folder, fields="name,type")

        with allure.step("Проверяем статус 200"):
            assert response.status_code == HTTPStatus.OK, response.text

        with allure.step("В ответе присутствуют только запрошенные поля"):
            body = response.json()
            assert "name" in body
            assert "type" in body
            assert "path" not in body

    @allure.title("Запрос несуществующего ресурса")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_meta_not_found(self, client: YandexDiskClient, created_folder: str):
        with allure.step(f"Удаляем папку: {created_folder}"):
            response = client.resources.delete(created_folder, permanently=True)
        with allure.step("GET метаинформация о несуществующем ресурсе"):
            response = client.resources.get_meta(created_folder)

        assert_error_response(response, HTTPStatus.NOT_FOUND, **NOT_FOUND_ERROR)

    @allure.title("Запрос без авторизации ")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_meta_unauthorized(self):
        import requests

        with allure.step("GET без токена"):
            response = requests.get(
                "https://cloud-api.yandex.net/v1/disk/resources",
                params={"path": "disk:/"},
            )

        assert_error_response(response, HTTPStatus.UNAUTHORIZED, **UNAUTHORIZED_ERROR)
