# envs to set before use this script
.ONESHELL:
VERSION:=$(shell cd .. && uvx --with hatch-vcs hatchling metadata version)
BUILD_DATE:="$(shell date +"%Y-%m-%d %H:%M")"
SOURCE_COMMIT=$(shell git rev-parse --short HEAD)
STAGE?=dist
TAG?=${VERSION}

help:
	@echo "Docker"

build: ## build docker image
	@cd .. && uv build
	DOCKER_BUILDKIT=1 cd .. && docker build \
			--progress=plain \
			--build-arg VERSION=${VERSION} \
			--build-arg GIT_SHA=${SOURCE_COMMIT} \
			--build-arg BUILD_DATE=${BUILD_DATE} \
			--platform=linux/amd64 \
			--cache-from unicef/hope-aurora:local \
			--cache-from unicef/hope-aurora:latest \
			-t unicef/hope-aurora:${VERSION} \
			-t unicef/hope-aurora:local \
			-f docker/Dockerfile .
	docker images | grep "${DOCKER_IMAGE}" | grep ${VERSION}

.run:
	cd .. && docker run \
	 		--rm \
			-p 8000:8000 \
			-p 8888:8888 \
			-e ADMIN_EMAIL="${ADMIN_EMAIL}" \
			-e ADMIN_PASSWORD="${ADMIN_PASSWORD}" \
			-e ALLOWED_HOSTS="*" \
			-e BROKER_URL="amqp://guest:guest@host.docker.internal:5672/" \
			-e CELERY_BROKER_URL="amqp://guest:guest@host.docker.internal:5672/" \
			-e CRONTAB_REDIS_URL="redis://host.docker.internal:6379/1" \
			-e CACHE_DEFAULT="redis://host.docker.internal:6379/0" \
			-e CSRF_COOKIE_SECURE=False \
			-e CSRF_TRUSTED_ORIGINS=http://localhost \
			-e DATABASE_URL="postgres://postgres:@host.docker.internal:5432/aurora" \
			-e DEBUG="0" \
			-e DJANGO_ADMIN_URL=admin/ \
			-e DJANGO_SETTINGS_MODULE=aurora.config.settings \
			-e FERNET_KEY=123 \
			-e LOGGING_LEVEL="DEBUG" \
			-e SECRET_KEY="really-unsafe-super-secret-key-just-for-testing" \
			-e SENTRY_DSN="${SENTRY_DSN}" \
			-e SOCIAL_AUTH_REDIRECT_IS_HTTPS="False" \
			-e SECURE_HSTS_PRELOAD=1 \
			-e SESSION_COOKIE_DOMAIN= \
			-e SESSION_COOKIE_SECURE=false \
			-e START_PROXY=1 \
			-e START_APP=1 \
			-e START_WORKER=0 \
			-e START_CRON=0 \
			-v ./~data:/init-scripts \
			${RUN_OPTIONS} \
			-t ${DOCKER_IMAGE} \
			${CMD}

run: ## Run docker build
	DOCKER_IMAGE=${DOCKER_IMAGE_NAME}:${VERSION} \
	$(MAKE) .run

check: ## Check docker build
	CMD='sh /usr/local/bin/check.sh' \
	DOCKER_IMAGE=${DOCKER_IMAGE_NAME}:${VERSION} \
	$(MAKE) .run

shell:  ## Run shell into docker
	DOCKER_IMAGE=${DOCKER_IMAGE_NAME}:${VERSION} \
	RUN_OPTIONS="-it" \
 	CMD='/bin/bash' \
	$(MAKE) .run
