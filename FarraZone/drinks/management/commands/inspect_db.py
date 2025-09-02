from django.core.management.base import BaseCommand
from django.db import connection

class Command(BaseCommand):
    help = 'Inspect database schema for the Marca model'

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            # Get table name for Marca model
            table_name = 'drinks_marca'
            
            # Get table columns
            cursor.execute(f"PRAGMA table_info({table_name});")
            columns = cursor.fetchall()
            
            self.stdout.write(self.style.SUCCESS(f'Columns in {table_name}:'))
            for col in columns:
                self.stdout.write(f"- {col[1]} ({col[2]})")
            
            # Check if 'activo' column exists
            activo_exists = any(col[1] == 'activo' for col in columns)
            self.stdout.write(self.style.SUCCESS(f"'activo' column exists: {activo_exists}"))
