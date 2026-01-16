from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Profile Model
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', default='avatars/default.png', blank=True)
    bio = models.TextField(max_length=500, blank=True)
    role = models.CharField(max_length=30, blank=True, default='Member') # e.g. Core Committee, Member

    def __str__(self):
        return f'{self.user.username} Profile'

# Signal to create/update profile automatically
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

# Event Model
class Event(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateTimeField()
    location = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    rsvp_link = models.URLField(blank=True)
    is_upcoming = models.BooleanField(default=True)

    def __str__(self):
        return self.title

# Video Model
class Video(models.Model):
    title = models.CharField(max_length=200)
    embed_url = models.URLField(help_text="YouTube/Vimeo Embed URL")
    creator = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

# Material Model
class Material(models.Model):
    MATERIAL_TYPES = (
        ('TUTORIAL', 'Tutorial'),
        ('SESSION', 'Recorded Session'),
        ('DATA', 'Data Analysis'),
    )
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='materials/')
    type = models.CharField(max_length=20, choices=MATERIAL_TYPES)
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
