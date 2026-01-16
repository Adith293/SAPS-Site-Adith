import os
import django
from django.utils import timezone
from datetime import timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saps_project.settings')
django.setup()

from django.contrib.auth import get_user_model
from saps_portal.models import Event, Video, Material, Profile

User = get_user_model()

# Create Superuser
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@saps.org', 'adminpassword')
    Profile.objects.filter(user=admin).update(role='Core Committee', bio='Administrator of SAPS Portal')
    print("Superuser 'admin' created.")
else:
    admin = User.objects.get(username='admin')
    print("Superuser 'admin' exists.")

# Create Sample Events
events = [
    {
        'title': 'Stargazing Night: Orion Nebula',
        'date': timezone.now() + timedelta(days=5),
        'location': 'College Roof',
        'description': 'Join us for a night of observation. We will be looking at the Orion Nebula and the Moon.',
        'image': None
    },
    {
        'title': 'Guest Lecture: Black Holes',
        'date': timezone.now() + timedelta(days=12),
        'location': 'Auditorium A',
        'description': 'Dr. Smith will discuss the latest findings on black holes and event horizons.',
        'image': None
    },
    {
        'title': 'SAPS Orientation 2025',
        'date': timezone.now() - timedelta(days=30),
        'location': 'Main Hall',
        'description': 'Orientation for new members.',
        'image': None
    }
]

for e_data in events:
    Event.objects.get_or_create(title=e_data['title'], defaults=e_data)

# Create Sample Videos
videos = [
    {
        'title': 'Understanding Exoplanets',
        'embed_url': 'https://www.youtube.com/embed/dQw4w9WgXcQ', # Placeholder
        'creator': admin,
        'description': 'A short documentary by the research team.'
    },
    {
        'title': 'Solar System Walkthrough',
        'embed_url': 'https://www.youtube.com/embed/libKVRa01L8',
        'creator': admin,
        'description': 'Visual tour of our solar system.'
    }
]

for v_data in videos:
    Video.objects.get_or_create(title=v_data['title'], defaults=v_data)

print("Sample data populated.")
