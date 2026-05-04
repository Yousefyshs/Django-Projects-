from django.contrib.auth.views import LogoutView
from django.urls import path

from .views import (
    CustomLoginView,
    analytics_view,
    manage_users_view,
    organizer_dashboard,
    participant_dashboard,
    role_selection_view,
    signup_view,
    visitor_dashboard,
)


urlpatterns = [
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("signup/", signup_view, name="signup"),
    path("role/", role_selection_view, name="role_selection"),
    path("dashboard/organizer/", organizer_dashboard, name="organizer_dashboard"),
    path("dashboard/participant/", participant_dashboard, name="participant_dashboard"),
    path("dashboard/visitor/", visitor_dashboard, name="visitor_dashboard"),
    path("dashboard/users/", manage_users_view, name="manage_users"),
    path("dashboard/analytics/", analytics_view, name="analytics"),
]
