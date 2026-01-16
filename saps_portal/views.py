from django.shortcuts import render, redirect
from django.views.generic import TemplateView, ListView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.utils import timezone
from .models import Event, Video, Material, Profile
from .forms import ProfileForm  # We need to create this form

class HomeView(TemplateView):
    template_name = 'saps_portal/home.html'

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'saps_portal/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['latest_events'] = Event.objects.filter(is_upcoming=True, date__gte=timezone.now()).order_by('date')[:3]
        context['latest_videos'] = Video.objects.order_by('-created_at')[:3]
        return context

class ActivityListView(ListView):
    model = Event
    template_name = 'saps_portal/activities.html'
    context_object_name = 'events'
    ordering = ['date']

    def get_queryset(self):
        # Default to upcoming, user can filter in template if we add logic
        return Event.objects.filter(date__gte=timezone.now()).order_by('date')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['past_events'] = Event.objects.filter(date__lt=timezone.now()).order_by('-date')
        return context

class VideoListView(ListView):
    model = Video
    template_name = 'saps_portal/videos.html'
    context_object_name = 'videos'
    ordering = ['-created_at']

class MaterialListView(ListView):
    model = Material
    template_name = 'saps_portal/learning.html'
    context_object_name = 'materials'
    ordering = ['-uploaded_at']

class StellariumView(TemplateView):
    template_name = 'saps_portal/stellarium.html'

class ProfileView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = 'saps_portal/profile.html'
    success_url = reverse_lazy('profile')

    def get_object(self):
        return self.request.user.profile
