from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('activities/', views.ActivityListView.as_view(), name='activities'),
    path('videos/', views.VideoListView.as_view(), name='videos'),
    path('learning/', views.MaterialListView.as_view(), name='learning'),
    path('stellarium/', views.StellariumView.as_view(), name='stellarium'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
]
