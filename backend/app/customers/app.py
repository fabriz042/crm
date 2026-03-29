from django.apps import AppConfig


class Configuration(AppConfig):
    name = 'app.customers'

    def ready(self):
        import app.customers.signals