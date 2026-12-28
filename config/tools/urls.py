from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_tool, name='add_tool'),
]