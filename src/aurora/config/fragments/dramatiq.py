from .. import env

DRAMATIQ_BROKER = {
    "BROKER": "dramatiq.brokers.rabbitmq.RabbitmqBroker",
    "OPTIONS": {"url": env("BROKER_URL")},
    "MIDDLEWARE": [],
}
DRAMATIQ_IGNORED_MODULES = ("adminactions.tasks",)
DRAMATIQ_CRONTAB = {
    # Redis is only used for the scheduler lock that stops two `crontab` processes running jobs twice.
    # Empty disables the lock, which is fine while a single scheduler runs.
    "REDIS_URL": env("CRONTAB_REDIS_URL") or None,
}
