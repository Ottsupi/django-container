from django.http import HttpRequest
from django.utils.functional import cached_property

from .schemas import BaseLazyUi, NavItem


class MainLazyUi(BaseLazyUi):
    @cached_property
    def nav(self) -> list[NavItem]:
        return [
            NavItem(
                label="Dashboard",
                url="main:index",
                icon="dashboard",
            ),
            NavItem(
                label="Attendance",
                url="attendance:index",
                icon="users",
            ),
        ]


def ui_context(request: HttpRequest) -> dict[str, BaseLazyUi]:
    return {"ui": MainLazyUi(request)}
