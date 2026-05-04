from django.urls import path
from . import views

urlpatterns = [
    path('register/<int:id>/', views.register_participant, name='register_participant'),
    path('competitions/<int:id>/submit/', views.submit_entry, name='submit_entry'),
    path('submissions/', views.my_submissions, name='my_submissions'),
    path('suggestions/', views.suggestion_create, name='suggestion_create'),
    path('suggestions/manage/', views.suggestions_manage, name='suggestions_manage'),
    path('competitions/<int:id>/review/', views.review_submissions, name='review_submissions'),
    path('submissions/<int:id>/review/', views.update_submission_review, name='update_submission_review'),
    path('competitions/<int:id>/announce-results/', views.announce_results, name='announce_results'),
]
