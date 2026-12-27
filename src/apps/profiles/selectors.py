from typing import TYPE_CHECKING

from . import models

if TYPE_CHECKING:
    from django.contrib.auth.base_user import AbstractBaseUser
    from django.contrib.auth.models import AnonymousUser


class ProfileSelector:
    @staticmethod
    def get_profile_by_user(
        user: AbstractBaseUser | AnonymousUser | None,
    ) -> models.Profile | None:
        """Return the profile for the given authenticated user, or None."""
        if user is None or not user.is_authenticated:
            return None
        return models.Profile.objects.filter(user=user).first()
