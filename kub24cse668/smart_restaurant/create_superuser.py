#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_restaurant.settings')
django.setup()

from django.contrib.auth.models import User

# Create superuser
if not User.objects.filter(username='admin').exists():
    user = User.objects.create_superuser(
        username='admin',
        email='admin@test.com',
        password='admin123'
    )
    print(f'Superuser created: {user.username}')
else:
    user = User.objects.get(username='admin')
    user.set_password('admin123')
    user.save()
    print(f'Superuser password updated: {user.username}')

