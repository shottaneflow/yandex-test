# Yandex Disk API — Test Suite

Автотесты для Yandex Disk REST API.  
Стек: **pytest · requests · allure-pytest · pydantic · python-dotenv · poetry**

---

## Структура проекта

```
.
├── client/
│   ├── base.py           # BaseClient: base_url + shared session
│   ├── resources.py      # ResourcesClient: /v1/disk/resources
│   ├── trash.py          # TrashClient: /v1/disk/trash/resources
│   └── client.py         # YandexDiskClient (фасад, владеет сессией)
├── models/
│   └── responses.py      # Pydantic-схемы: LinkResponse, ErrorResponse, ResourceResponse
├── utils/
│   └── assertions.py     # Переиспользуемые хелперы: assert_link_response, assert_error_response, …
├── data/
│   └── constants.py      # BASE_URL, TEST_FOLDER_PREFIX, PUBLIC_FILE_URL
├── tests/
│   └── http/
│       └── v1_disk_resources/
│           ├── test_put_create_folder.py   # PUT    /v1/disk/resources
│           ├── test_get_meta.py            # GET    /v1/disk/resources
│           ├── test_delete_resource.py     # DELETE /v1/disk/resources
│           └── test_post_upload_by_url.py  # POST   /v1/disk/resources/upload
├── conftest.py
├── pyproject.toml
├── .env
└── README.md
```

---

## Быстрый старт

### 1. Установите Poetry

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### 2. Установите зависимости

```bash
poetry install
```

### 3. Создайте файл `.env`

Откройте `.env` и вставьте токен:

```env
OAUTH_TOKEN=ваш_токен...
```

---

## Запуск тестов

```bash
# Все тесты
poetry run pytest

# Конкретный файл
poetry run pytest tests/http/v1_disk_resources/test_put_create_folder.py

# Конкретный тест
poetry run pytest tests/http/v1_disk_resources/test_put_create_folder.py::TestCreateFolder::test_create_folder_success

# С live-выводом 
poetry run pytest -s
```

---

## Allure-отчёт

Результаты сохраняются в `allure-results/` автоматически.

```bash
# Установите Allure 
brew install allure       

# Открыть отчёт в браузере
allure serve allure-results
```
