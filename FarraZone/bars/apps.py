from django.apps import AppConfig

class BarsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'bars'
    
    def ready(self):
        import bars.models  # Importamos el archivo models que contiene la señal