import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "peluqueria_app.settings")
django.setup()

from django.contrib.auth.models import User

username = "admin"
email = "admin@example.com"
password = "admin123"

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username, email, password)
    print("✅ Superusuario creado correctamente.")
else:
    print("⚠️ El superusuario ya existe.")
