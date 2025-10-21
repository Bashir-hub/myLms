from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_live_session, name='create_live_session'),
    path('join/', views.join_live_sessions, name='join_live_sessions'),
]