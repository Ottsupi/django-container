from django.http.request import HttpRequest
from django.utils.functional import cached_property

from .models import Profile
from .selectors import ProfileSelector


class LazyProfile:
    """Lazily load and cache the current user's profile on first access."""

    def __init__(self, request: HttpRequest) -> None:
        self._request = request

    @cached_property
    def profile(self) -> Profile | None:
        if self._request.user.is_authenticated:
            return ProfileSelector.get_profile_by_user(self._request.user)
        return None

    def __bool__(self) -> bool:
        return self.profile is not None

    def __str__(self) -> str:
        return str(self.profile) if self.profile is not None else ""

    def __getattr__(self, name: str):
        if self.profile is None:
            raise AttributeError(name)
        return getattr(self.profile, name)


def user_profile(request: HttpRequest) -> dict[str, LazyProfile]:
    return {"user_profile": LazyProfile(request)}
