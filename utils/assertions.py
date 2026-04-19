import allure
import requests
from http import HTTPStatus
from models.responses import LinkResponse, ErrorResponse, ResourceResponse


def assert_link_response(
    response: requests.Response,
    expected_status: int = HTTPStatus.CREATED,
    expected_method: str = "GET",
) -> LinkResponse:
    """Проверяет статус и валидирует LinkResponse. Возвращает объект для дополнительных проверок."""
    with allure.step(f"Проверяем статус {expected_status}"):
        assert (
            response.status_code == expected_status
        ), f"Ожидали {expected_status}, получили {response.status_code}: {response.text}"
    with allure.step("Валидируем схему LinkResponse"):
        body = LinkResponse(**response.json())
        assert body.method == expected_method
        assert body.href
    return body


def assert_resource_response(
    response: requests.Response,
    expected_path: str = None,
    expected_type: str = None,
) -> ResourceResponse:
    """Проверяет статус 200 и валидирует ResourceResponse."""
    with allure.step("Проверяем статус 200"):
        assert (
            response.status_code == HTTPStatus.OK
        ), f"Ожидали 200, получили {response.status_code}: {response.text}"
    with allure.step("Валидируем схему ResourceResponse"):
        body = ResourceResponse(**response.json())
        if expected_path:
            assert (
                body.path == expected_path
            ), f"path: {body.path!r} != {expected_path!r}"
        if expected_type:
            assert (
                body.type == expected_type
            ), f"type: {body.type!r} != {expected_type!r}"
    return body


def assert_error_response(
    response: requests.Response,
    expected_status: int,
    error: str = None,
    description: str = None,
    message: str = None,
) -> ErrorResponse:
    """Проверяет статус и валидирует ErrorResponse."""
    with allure.step(f"Проверяем статус {expected_status}"):
        assert (
            response.status_code == expected_status
        ), f"Ожидали {expected_status}, получили {response.status_code}: {response.text}"
    with allure.step("Валидируем схему ErrorResponse"):
        body = ErrorResponse(**response.json())
        if error:
            assert body.error == error, f"error: {body.error!r} != {error!r}"
        if description:
            assert (
                body.description == description
            ), f"description: {body.description!r} != {description!r}"
        if message:
            assert body.message == message, f"message: {body.message!r} != {message!r}"
    return body
