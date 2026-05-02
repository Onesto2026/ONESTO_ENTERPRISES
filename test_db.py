import django
import os
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onesto.settings')
django.setup()

try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        row = cursor.fetchone()
    print("Database connection successfully established! Result:", row[0])
except Exception as e:
    print("Failed to connect to the database:", e)
