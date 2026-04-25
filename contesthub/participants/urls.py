from django.urls import path
from . import views

urlpatterns = [
    path('register/<int:id>/', views.register_participant, name='register_participant'),
]