from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ParticipantForm
from competitions.models import Competition


def register_participant(request, id):
    competition = get_object_or_404(Competition, id=id)

    if request.method == "POST":
        form = ParticipantForm(request.POST, competition=competition)
        if form.is_valid():
            participant = form.save(commit=False)
            participant.competition = competition
            participant.save()
            messages.success(request, "تم تسجيلك في المسابقة بنجاح.")
            return redirect("competition_detail", id=competition.id)
    else:
        form = ParticipantForm(competition=competition)

    return render(
        request,
        "participants/register.html",
        {
            "form": form,
            "competition": competition,
        },
    )
