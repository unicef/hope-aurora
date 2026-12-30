from typing import TYPE_CHECKING

from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import Permission
from django.db.models import Model, Q, QuerySet
from django.utils import timezone

from ..core.models import Organization, Project
from .models import AuroraRole, User

if TYPE_CHECKING:
    from django.contrib.auth.models import AnonymousUser


class AuroraAuthBackend(BaseBackend):
    """Resolve users and their permissions, never credentials.

    `authenticate` is deliberately not implemented: password login is only available when a backend
    supporting it is listed in EXTRA_AUTHENTICATION_BACKENDS.
    """

    def get_user(self, user_id: int) -> "User|None":
        return User.objects.filter(pk=user_id, is_active=True).first()

    def _get_permissions(
        self, user_obj: "User|AnonymousUser", obj: "Model|None", cache_name: str, granted: Q
    ) -> set[str]:
        if not user_obj.is_active or user_obj.is_anonymous or obj is not None:
            return set()
        if not hasattr(user_obj, cache_name):
            perms: QuerySet[Permission] = Permission.objects.all()
            if not user_obj.is_superuser:
                perms = perms.filter(granted)
            names = perms.order_by().values_list("content_type__app_label", "codename")
            setattr(user_obj, cache_name, {f"{app_label}.{codename}" for app_label, codename in names})
        return getattr(user_obj, cache_name)

    def get_user_permissions(self, user_obj: "User|AnonymousUser", obj: "Model|None" = None) -> set[str]:
        return self._get_permissions(user_obj, obj, "_user_perm_cache", Q(user=user_obj.pk))

    def get_group_permissions(self, user_obj: "User|AnonymousUser", obj: "Model|None" = None) -> set[str]:
        return self._get_permissions(user_obj, obj, "_group_perm_cache", Q(group__user=user_obj.pk))

    def has_module_perms(self, user_obj: "User|AnonymousUser", app_label: str) -> bool:
        return any(perm.startswith(f"{app_label}.") for perm in self.get_all_permissions(user_obj))

    def has_perm(self, user_obj: "User|AnonymousUser", perm: str, obj: "Model|None" = None) -> bool:
        if not user_obj.is_authenticated:
            return False
        from aurora.registration.models import Registration

        if obj and obj._meta.app_label in ["core", "registration"]:
            if isinstance(obj, Organization):
                qs = AuroraRole.objects.filter(organization=obj)
            elif isinstance(obj, Project):
                qs = AuroraRole.objects.filter(project=obj)
            elif isinstance(obj, Registration):
                qs = AuroraRole.objects.filter(registration=obj)
            else:
                raise ValueError("{obj} must be one instance of Organization|Project|Registration|")
            app_label, perm_name = perm.split(".")
            return (
                qs.filter(
                    user=user_obj,
                    role__permissions__codename=perm_name,
                    role__permissions__content_type__app_label=app_label,
                )
                .filter(valid_from__lte=timezone.now())
                .filter(Q(valid_until__gte=timezone.now()) | Q(valid_until__isnull=True))
                .exists()
            )

        return user_obj.is_active and super().has_perm(user_obj, perm, obj=obj)
