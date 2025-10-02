from django.apps import AppConfig


class PreventiviConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'preventivi'

from django.apps import AppConfig

class PreventiviConfig(AppConfig):
    name = 'preventivi'

    def ready(self):
        import preventivi.signals

