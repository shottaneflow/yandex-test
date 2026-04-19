from pydantic import BaseModel
from typing import Optional, Any


class LinkResponse(BaseModel):
    """Ответ со ссылкой (Link object) — возвращается при создании папки, удалении, и т.д."""

    href: str
    method: str
    templated: bool


class ErrorResponse(BaseModel):
    """Стандартный объект ошибки."""

    error: str
    description: Optional[str] = None
    message: Optional[str] = None
    details: Optional[Any] = None


class ResourceResponse(BaseModel):
    """Метаинформация о ресурсе (файл или папка)."""

    name: str
    path: str
    type: str
    created: str
    modified: str
    md5: Optional[str] = None
    mime_type: Optional[str] = None
    size: Optional[int] = None
    public_key: Optional[str] = None
    public_url: Optional[str] = None


class UploadLinkResponse(BaseModel):
    """Расширенный Link для получения ссылки на загрузку файла."""

    href: str
    method: str
    templated: bool
    operation_id: Optional[str] = None
