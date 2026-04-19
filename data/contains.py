BASE_URL = "https://cloud-api.yandex.net"
TEST_FOLDER_PREFIX = "disk:/test_autofolder_"
PUBLIC_FILE_URL = (
    "https://habrastorage.org/r/w1560/webt/ph/zf/u-/phzfu-k4-p9oziyx7mdybsdxv8k.jpeg"
)

UNAUTHORIZED_ERROR = dict(
    error="UnauthorizedError",
    description="Unauthorized",
    message="Не авторизован.",
)
NOT_FOUND_ERROR = dict(
    error="DiskNotFoundError",
    description="Resource not found.",
    message="Не удалось найти запрошенный ресурс.",
)
FIELD_PATH_REQUIRED = dict(
    error="FieldValidationError",
    description='Error validating field "path": This field is required.',
    message='Ошибка проверки поля "path": Это поле является обязательным.',
)
