from dataclasses import dataclass

from django.http import HttpRequest
from django.utils.functional import cached_property


@dataclass(frozen=True)
class NavItem:
    label: str
    url: str
    icon: str | None = None


class BaseLazyUi:
    def __init__(self, request: HttpRequest) -> None:
        self._request = request

    @cached_property
    def nav(self) -> list[NavItem]:
        return []
