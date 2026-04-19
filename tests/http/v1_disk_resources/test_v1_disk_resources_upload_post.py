import allure
import pytest
from client.client import YandexDiskClient
from http import HTTPStatus
from data.contains import PUBLIC_FILE_URL, UNAUTHORIZED_ERROR
from utils.assertions import assert_link_response, assert_error_response


@allure.feature("Resources")
@allure.story("POST /v1/disk/resources/upload Загрузка файла по URL")
class TestUploadByUrl:

    @allure.title("Успешная инициация загрузки файла по внешнему URL")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_upload_by_url_success(self, client: YandexDiskClient, created_folder: str):

        with allure.step(f"POST upload file to {created_folder}"):
            response = client.resources.upload_by_url(created_folder, PUBLIC_FILE_URL)

        body = assert_link_response(
            response, HTTPStatus.ACCEPTED, expected_method="GET"
        )

        with allure.step("href содержит ссылку на статус асинхронной операции"):
            assert body.href
            assert body.templated is False

    @allure.title("Загрузка по URL без обязательного параметра url")
    @allure.severity(allure.severity_level.NORMAL)
    def test_upload_by_url_missing_url(
        self, client: YandexDiskClient, unique_folder_path: str
    ):
        with allure.step("POST upload без параметра url"):
            response = client.resources.session.post(
                f"{client.resources.base_url}/v1/disk/resources/upload",
                params={"path": f"{unique_folder_path}_file.txt"},
            )

        assert_error_response(
            response,
            HTTPStatus.BAD_REQUEST,
            error="FieldValidationError",
            description='Error validating field "url": This field is required.',
            message='Ошибка проверки поля "url": Это поле является обязательным.',
        )

    @allure.title("Загрузка по URL без авторизации")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_upload_by_url_unauthorized(self, unique_folder_path: str):
        import requests

        with allure.step("POST upload без токена"):
            response = requests.post(
                "https://cloud-api.yandex.net/v1/disk/resources/upload",
                params={
                    "path": f"{unique_folder_path}_file.txt",
                    "url": PUBLIC_FILE_URL,
                },
            )

        assert_error_response(response, HTTPStatus.UNAUTHORIZED, **UNAUTHORIZED_ERROR)
