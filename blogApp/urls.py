from django.urls import path
from . import views

urlpatterns = [
    path('status/', views.status, name='status'),
    path('', views.home, name='home'),
    path('destinations/', views.destinations, name='destinations'),
    path('travel-tips/', views.travel_tips, name='travel_tips'),
]