from .. import env

CELERY_BROKER_URL = env("CELERY_BROKER_URL")
# Celery 5 has no amqp:// result backend; rpc:// sends results back over the same RabbitMQ broker.
CELERY_RESULT_BACKEND = "rpc://"
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_RESULT_SERIALIZER = "json"
CELERY_TIMEZONE = "UTC"
