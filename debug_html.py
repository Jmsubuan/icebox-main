import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test import Client
from incubator.models import User

client = Client()
user = User.objects.filter(role='admin').first() or User.objects.first()
client.force_login(user)

response = client.get('/startups/1/milestones/1/')
html = response.content.decode('utf-8')

for line in html.split('\n'):
    if 'data-global-template' in line:
        print(line.strip())
