from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import UserProfile
from .forms import CompetitionForm
from .models import Competition


def competition_list(request):
    competitions = Competition.objects.select_related("organizer").annotate(
        submissions_count=Count("submissions")
    )
    q = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()
    if q:
        competitions = competitions.filter(Q(title__icontains=q) | Q(description__icontains=q))
    if status:
        competitions = competitions.filter(status=status)
    return render(
        request,
        "competitions/list.html",
        {"competitions": competitions, "search_query": q, "status_filter": status},
    )


def competition_detail(request, id):
    competition = get_object_or_404(
        Competition.objects.select_related("organizer").prefetch_related("submissions__participant"),
        id=id,
    )
    return render(
        request,
        "competitions/detail.html",
        {"competition": competition},
    )


@login_required
def competition_create(request):
    if request.user.profile.role != UserProfile.Role.ORGANIZER:
        messages.error(request, "إنشاء المسابقة متاح للمسؤول فقط.")
        return redirect("role_selection")

    if request.method == "POST":
        form = CompetitionForm(request.POST, request.FILES)
        if form.is_valid():
            competition = form.save(commit=False)
            competition.organizer = request.user
            competition.save()
            messages.success(request, "تم إنشاء المسابقة بنجاح.")
            return redirect("competition_detail", id=competition.id)
    else:
        form = CompetitionForm()

    return render(
        request,
        "competitions/form.html",
        {"form": form, "page_title": "إنشاء مسابقة"},
    )


@login_required
def competition_manage(request):
    if request.user.profile.role != UserProfile.Role.ORGANIZER:
        messages.error(request, "إدارة المسابقات متاحة للمسؤول فقط.")
        return redirect("role_selection")

    competitions = Competition.objects.filter(organizer=request.user).annotate(
        submissions_count=Count("submissions")
    )
    return render(request, "competitions/manage_list.html", {"competitions": competitions})


@login_required
def competition_update(request, id):
    if request.user.profile.role != UserProfile.Role.ORGANIZER:
        messages.error(request, "تعديل المسابقة متاح للمسؤول فقط.")
        return redirect("role_selection")

    competition = get_object_or_404(Competition, id=id, organizer=request.user)
    if request.method == "POST":
        form = CompetitionForm(request.POST, request.FILES, instance=competition)
        if form.is_valid():
            form.save()
            messages.success(request, "تم تعديل المسابقة بنجاح.")
            return redirect("competition_detail", id=competition.id)
    else:
        form = CompetitionForm(instance=competition)

    return render(
        request,
        "competitions/form.html",
        {"form": form, "page_title": "تعديل مسابقة"},
    )


@login_required
def competition_delete(request, id):
    if request.user.profile.role != UserProfile.Role.ORGANIZER:
        messages.error(request, "حذف المسابقة متاح للمسؤول فقط.")
        return redirect("role_selection")

    competition = get_object_or_404(Competition, id=id, organizer=request.user)
    if request.method == "POST":
        competition.delete()
        messages.success(request, "تم حذف المسابقة.")
        return redirect("competition_manage")

    return render(
        request,
        "competitions/delete_confirm.html",
        {"competition": competition},
    )
