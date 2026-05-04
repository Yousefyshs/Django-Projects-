from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CompetitionForm
from .models import Competition


def competition_list(request):
    competitions = Competition.objects.select_related("organizer").prefetch_related("submissions")
    return render(
        request,
        "competitions/list.html",
        {"competitions": competitions},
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
