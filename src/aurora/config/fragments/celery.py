from .. import env

CELERY_BROKER_URL = env("CELERY_BROKER_URL")
# Celery 5 has no amqp:// result backend; rpc:// sends results back over the same RabbitMQ broker.
CELERY_RESULT_BACKEND = "rpc://"
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_RESULT_SERIALIZER = "json"
CELERY_TIMEZONE = "UTC"
# Replicated queues. An existing classic queue must be deleted first: RabbitMQ cannot change its type.
CELERY_TASK_DEFAULT_QUEUE_TYPE = "quorum"
# RabbitMQ 4 rejects the transient non-exclusive queues Celery uses for remote control by default.
CELERY_CONTROL_QUEUE_EXCLUSIVE = True
