from django.urls import path
from . import views

urlpatterns = [
    path('', views.competition_list, name='competition_list'),
    path('create/', views.competition_create, name='competition_create'),
    path('manage/', views.competition_manage, name='competition_manage'),
    path('<int:id>/edit/', views.competition_update, name='competition_update'),
    path('<int:id>/delete/', views.competition_delete, name='competition_delete'),
    path('<int:id>/', views.competition_detail, name='competition_detail'),
]
