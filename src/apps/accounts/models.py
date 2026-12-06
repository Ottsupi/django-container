import uuid
from typing import ClassVar

from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.expressions import Combinable
from django.utils.translation import gettext_lazy as _


class UserManager(BaseUserManager["User"]):
    """Define a model manager for User model with no username field."""

    def _create_user(
        self, email: str, password: str | None = None, **kwargs: object
    ) -> User:
        if not email:
            msg = "Account must have email"
            raise ValueError(msg)
        email = self.normalize_email(email)
        user = self.model(email=email, **kwargs)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(
        self, email: str, password: str | None = None, **kwargs: object
    ) -> User:
        if not email:
            msg = "Account must have password"
            raise ValueError(msg)
        kwargs.setdefault("is_staff", False)
        kwargs.setdefault("is_superuser", False)
        return self._create_user(email, password, **kwargs)

    def create_superuser(
        self, email: str, password: str | None = None, **kwargs: object
    ) -> User:
        kwargs.setdefault("is_staff", True)
        kwargs.setdefault("is_superuser", True)

        if kwargs.get("is_staff") is not True:
            msg = "Superuser must be staff"
            raise ValueError(msg)
        if kwargs.get("is_superuser") is not True:
            msg = "Superuser must be superuser"
            raise ValueError(msg)

        return self._create_user(email, password, **kwargs)


class User(AbstractUser):
    id: models.UUIDField[uuid.UUID | Combinable, uuid.UUID] = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )
    username = None  # type: ignore[assignment]
    email: models.EmailField[str | Combinable, str] = models.EmailField(
        _("email address"),
        max_length=254,
        unique=True,
    )

    # pyrefly: ignore[bad-override]
    USERNAME_FIELD: ClassVar[str] = "email"
    REQUIRED_FIELDS: ClassVar[list[str]] = []

    # pyrefly: ignore[bad-override]
    objects: ClassVar[UserManager] = UserManager()

    def __str__(self) -> str:
        return self.email
