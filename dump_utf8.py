import os
import django
from django.core.management import call_command

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "preschool.settings")  # Update with your actual settings file
django.setup()

with open("data.json", "w", encoding="utf-8") as f:
    call_command("dumpdata", exclude=['auth', 'contenttypes', 'sessions'], indent=2, stdout=f)
    