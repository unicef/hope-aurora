"""Passwords are refused by default, and limited to superusers when explicitly enabled."""

from base64 import b64encode

import pytest
from django.contrib.auth.models import AnonymousUser, Permission
from django.test import Client
from testutils.factories import SuperUserFactory, UserFactory
from testutils.perms import user_grant_permissions

from aurora.security.backend import AuroraAuthBackend

DEFAULT_BACKENDS = [
    "aurora.security.backend.AuroraAuthBackend",
    "social_core.backends.azuread_tenant.AzureADTenantOAuth2",
]
PASSWORD_FIELD = 'name="password"'


@pytest.fixture
def password_login_disabled(settings):
    settings.AUTHENTICATION_BACKENDS = DEFAULT_BACKENDS
    settings.LOGIN_ENABLED = False


def _form_login(user) -> bool:
    client = Client()
    client.post("/login/", {"username": user.username, "password": "password"})
    return "_auth_user_id" in client.session


def _basic_auth_login(user) -> bool:
    credentials = b64encode(f"{user.username}:password".encode()).decode()
    response = Client().get("/api/project/", headers={"Authorization": f"Basic {credentials}"})
    return response.status_code == 200


@pytest.mark.parametrize("login", [_form_login, _basic_auth_login])
class TestPasswordLogin:
    def test_superuser_is_accepted_when_enabled(self, db, login):
        assert login(SuperUserFactory())

    @pytest.mark.parametrize(
        "flags",
        [{}, {"is_staff": True}, {"is_superuser": True}, {"is_staff": True, "is_superuser": True, "is_active": False}],
    )
    def test_others_are_refused_when_enabled(self, db, login, flags):
        assert not login(UserFactory(**{"is_staff": False, "is_superuser": False, **flags}))

    def test_superuser_is_refused_by_default(self, db, login, password_login_disabled):
        assert not login(SuperUserFactory())


@pytest.mark.parametrize("url", ["/login/", "/admin/login/"])
class TestLoginForm:
    def test_shown_when_enabled(self, db, client, url):
        assert PASSWORD_FIELD in client.get(url).content.decode()

    def test_hidden_by_default(self, db, client, url, password_login_disabled):
        content = client.get(url).content.decode()
        assert PASSWORD_FIELD not in content
        assert "Azure" in content


class TestPermissions:
    """Azure and token users get their permissions from this backend only."""

    @pytest.fixture(autouse=True)
    def _default_backends(self, password_login_disabled):
        pass

    def test_group_permission(self, user):
        with user_grant_permissions(user, "core.view_project"):
            assert user.has_perm("core.view_project")
            assert user.has_module_perms("core")
            assert not user.has_perm("core.change_project")
            assert not user.has_module_perms("registration")

    def test_direct_permission(self, user):
        user.user_permissions.add(Permission.objects.get(content_type__app_label="core", codename="view_project"))
        assert user.get_all_permissions() == {"core.view_project"}
        assert user.has_module_perms("core")

    def test_superuser_lists_every_permission(self, db):
        assert len(SuperUserFactory().get_all_permissions()) == Permission.objects.count()

    def test_inactive_and_anonymous_hold_nothing(self, user):
        with user_grant_permissions(user, "core.view_project"):
            user.is_active = False
            assert not user.has_perm("core.view_project")
            assert not user.has_module_perms("core")
        assert AnonymousUser().get_all_permissions() == set()

    def test_session_user_is_resolved_only_while_active(self, user):
        backend = AuroraAuthBackend()
        assert backend.get_user(user.pk) == user
        user.is_active = False
        user.save()
        assert backend.get_user(user.pk) is None
