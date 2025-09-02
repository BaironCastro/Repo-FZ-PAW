from django.apps import AppConfig

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
    
    def ready(self):
        from django.db import connection
        if connection.vendor == 'mysql':
            # Asegurarse de que la tabla de usuarios se cree primero
            from django.db import migrations
            migrations.Migration.dependencies = [
                ('accounts', '0001_initial'),
            ]