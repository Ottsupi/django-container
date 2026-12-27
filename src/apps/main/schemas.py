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

    @property
    def request(self) -> HttpRequest:
        return self._request

    @cached_property
    def nav(self) -> list[NavItem]:
        return []

    def get_user_role(self) -> str:
        user = self._request.user
        if getattr(user, "is_superuser", False):
            return "Super Admin"
        if getattr(user, "is_staff", False):
            return "Admin"
        return "User"

    @cached_property
    def user_role(self) -> str:
        return self.get_user_role()

    def get_base_template(self) -> str:
        user = self._request.user
        if getattr(user, "is_staff", False):
            return "base/admin_sidebar.html"
        return "base/blank.html"

    @cached_property
    def base_template(self) -> str:
        return self.get_base_template()
