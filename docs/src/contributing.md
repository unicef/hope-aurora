# Contributing


Install [uv](https://docs.astral.sh/uv/)


    git clone https://github.com/unicef/hope-aurora
    uv venv .venv --python 3.14
    source .venv/bin/activate
    uv sync --all-extras
    pre-commit install --hook-type pre-commit --hook-type pre-push


## Run tests

    pytests tests

## Run Selenium tests (ONLY)

    pytests tests -m selenium


## Run Selenium any tests

    pytests tests --selenium


!!! note

    You can disable selenium headless mode (show the browser activity on the screen) using  `--show-browser` flag




## Run local server


    ./manage.py runserver


### Password login

By default Aurora only accepts Azure AD logins: username/password is refused everywhere, including
API Basic authentication, and the login forms are hidden.

To login locally with a password, enable a backend that supports it:

    export EXTRA_AUTHENTICATION_BACKENDS="unicef_security.backends.SuperuserModelBackend"

Only users that are both staff and superuser can login this way.

!!! warning

    This is intended for localhost only. Do not set it in deployed environments.

!!! note

    To facilitate developing you can use, instead:

        export EXTRA_AUTHENTICATION_BACKENDS="dev_tools.any_user_backend.AnyUserAuthBackend"

    It creates any user whose name starts with `admin` or `user` at login.
    It works only on localhost and if `DEBUG=True`



## Docker compose

Alternatively you can use provided docker compose for development

    docker compose up

Alternatively you can use provided docker compose for development

    docker compose up
