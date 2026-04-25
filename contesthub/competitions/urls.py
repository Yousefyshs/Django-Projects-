from django.urls import path
from . import views

urlpatterns = [
    path('', views.competition_list, name='competition_list'),
    path('<int:id>/', views.competition_detail, name='competition_detail'),
    path('create/', views.competition_create, name='competition_create'),
]
