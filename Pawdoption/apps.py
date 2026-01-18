from django.apps import AppConfig

class GamelibConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Pawdoption'

    def ready(self):
        from . import signals

