from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib.auth.models import User
from django.db.models import Count, Q
from django.shortcuts import redirect, render
from django.urls import reverse

from competitions.models import Competition
from participants.models import Submission, Suggestion

from .forms import RoleSelectionForm, SignUpForm
from .models import UserProfile


def user_dashboard_url(user):
    role = user.profile.role
    if role == UserProfile.Role.ORGANIZER:
        return "organizer_dashboard"
    if role == UserProfile.Role.PARTICIPANT:
        return "participant_dashboard"
    return "role_selection"


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"

    def get_success_url(self):
        return reverse("role_selection")


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("role_selection")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "تم إنشاء الحساب. اختر نوع الاستخدام للمتابعة.")
            return redirect("role_selection")
    else:
        form = SignUpForm()

    return render(request, "accounts/signup.html", {"form": form})


@login_required
def role_selection_view(request):
    profile = request.user.profile

    if request.method == "POST":
        form = RoleSelectionForm(request.POST)
        if form.is_valid():
            profile.role = form.cleaned_data["role"]
            profile.save(update_fields=["role"])
            messages.success(request, "تم تحديث نوع المستخدم.")
            return redirect(user_dashboard_url(request.user))
    else:
        initial_role = profile.role if profile.role != UserProfile.Role.UNDECIDED else None
        form = RoleSelectionForm(initial={"role": initial_role})

    return render(request, "accounts/role_selection.html", {"form": form})


@login_required
def organizer_dashboard(request):
    if request.user.profile.role != UserProfile.Role.ORGANIZER:
        messages.error(request, "هذه اللوحة مخصصة للمسؤول.")
        return redirect("role_selection")

    competitions = Competition.objects.filter(organizer=request.user).annotate(
        submissions_count=Count("submissions")
    )
    submissions = Submission.objects.filter(competition__organizer=request.user).select_related(
        "competition", "participant"
    )[:5]
    stats = {
        "competitions_count": competitions.count(),
        "submissions_count": Submission.objects.filter(competition__organizer=request.user).count(),
        "participants_count": User.objects.filter(submissions__competition__organizer=request.user).distinct().count(),
        "suggestions_count": Suggestion.objects.count(),
    }
    notifications = request.user.notifications.all()[:6]
    return render(
        request,
        "accounts/dashboard_organizer.html",
        {
            "competitions": competitions[:6],
            "submissions": submissions,
            "stats": stats,
            "notifications": notifications,
        },
    )


@login_required
def participant_dashboard(request):
    if request.user.profile.role != UserProfile.Role.PARTICIPANT:
        messages.error(request, "هذه اللوحة مخصصة للمشارك.")
        return redirect("role_selection")

    competitions = Competition.objects.filter(status=Competition.Status.ACTIVE)
    q = request.GET.get("q", "").strip()
    if q:
        competitions = competitions.filter(Q(title__icontains=q) | Q(description__icontains=q))

    submissions = Submission.objects.filter(participant=request.user).select_related("competition")[:6]
    notifications = request.user.notifications.all()[:6]
    return render(
        request,
        "accounts/dashboard_participant.html",
        {
            "competitions": competitions[:6],
            "submissions": submissions,
            "notifications": notifications,
            "search_query": q,
        },
    )


def visitor_dashboard(request):
    competitions = Competition.objects.filter(
        status__in=[Competition.Status.ACTIVE, Competition.Status.RESULTS]
    ).select_related("organizer")
    q = request.GET.get("q", "").strip()
    if q:
        competitions = competitions.filter(Q(title__icontains=q) | Q(description__icontains=q))

    return render(
        request,
        "accounts/dashboard_visitor.html",
        {"competitions": competitions, "search_query": q},
    )


@login_required
def manage_users_view(request):
    if request.user.profile.role != UserProfile.Role.ORGANIZER:
        messages.error(request, "هذه الصفحة مخصصة للمسؤول.")
        return redirect("role_selection")

    users = User.objects.select_related("profile").annotate(
        submissions_count=Count("submissions", distinct=True)
    ).order_by("username")
    return render(request, "accounts/manage_users.html", {"users": users})


@login_required
def analytics_view(request):
    if request.user.profile.role != UserProfile.Role.ORGANIZER:
        messages.error(request, "هذه الصفحة مخصصة للمسؤول.")
        return redirect("role_selection")

    competitions = Competition.objects.filter(organizer=request.user).annotate(
        submissions_count=Count("submissions"),
        winners_count=Count("submissions", filter=Q(submissions__is_winner=True)),
    )
    return render(request, "accounts/analytics.html", {"competitions": competitions})
