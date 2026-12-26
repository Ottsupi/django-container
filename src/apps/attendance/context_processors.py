from django.http.request import HttpRequest
from django.utils.functional import cached_property

from apps.main import schemas as main_schemas


class AttendanceLazyUi(main_schemas.BaseLazyUi):
    @cached_property
    def nav(self) -> list[main_schemas.NavItem]:
        return [
            main_schemas.NavItem(
                label="Dashboard",
                url="main:index",
                icon="dashboard",
            ),
            main_schemas.NavItem(
                label="Org Unit",
                url="",
                icon="home",
            ),
            main_schemas.NavItem(
                label="Sessions",
                url="attendance:index",
                icon="session",
            ),
            main_schemas.NavItem(
                label="Members",
                url="attendance:index",
                icon="users",
            ),
        ]

    def get_user_role(self) -> str:
        return super().get_user_role()


def ui_context(request: HttpRequest) -> dict[str, main_schemas.BaseLazyUi]:
    match = request.resolver_match
    if match is None or match.app_name != "attendance":
        return {}

    return {"ui": AttendanceLazyUi(request)}
