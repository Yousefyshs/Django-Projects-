from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import ParticipantForm, SubmissionForm, SuggestionForm
from competitions.models import Competition
from .models import Submission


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


@login_required
def submit_entry(request, id):
    competition = get_object_or_404(Competition, id=id)

    if competition.status != Competition.Status.ACTIVE:
        messages.error(request, "لا يمكن استقبال مشاركات لهذه المسابقة حاليًا.")
        return redirect("competition_detail", id=competition.id)

    submission = Submission.objects.filter(
        competition=competition,
        participant=request.user,
    ).first()

    if request.method == "POST":
        form = SubmissionForm(
            request.POST,
            request.FILES,
            competition=competition,
            instance=submission,
        )
        if form.is_valid():
            submission = form.save(commit=False)
            submission.competition = competition
            submission.participant = request.user
            submission.save()
            messages.success(request, "تم إرسال مشاركتك بنجاح.")
            return redirect("my_submissions")
    else:
        form = SubmissionForm(competition=competition, instance=submission)

    return render(
        request,
        "participants/submission_form.html",
        {"form": form, "competition": competition, "submission": submission},
    )


@login_required
def my_submissions(request):
    submissions = Submission.objects.select_related("competition").filter(participant=request.user)
    return render(
        request,
        "participants/my_submissions.html",
        {"submissions": submissions},
    )


@login_required
def suggestion_create(request):
    if request.method == "POST":
        form = SuggestionForm(request.POST)
        if form.is_valid():
            suggestion = form.save(commit=False)
            suggestion.user = request.user
            suggestion.save()
            messages.success(request, "تم إرسال اقتراحك بنجاح.")
            return redirect("suggestion_create")
    else:
        form = SuggestionForm()

    return render(request, "participants/suggestion_form.html", {"form": form})


@login_required
def review_submissions(request, id):
    competition = get_object_or_404(Competition, id=id, organizer=request.user)
    submissions = competition.submissions.select_related("participant")
    return render(
        request,
        "participants/review_submissions.html",
        {"competition": competition, "submissions": submissions},
    )


@login_required
def update_submission_review(request, id):
    submission = get_object_or_404(
        Submission.objects.select_related("competition"),
        id=id,
        competition__organizer=request.user,
    )

    if request.method == "POST":
        review_status = request.POST.get("review_status", Submission.ReviewStatus.PENDING)
        score = request.POST.get("score")
        submission.review_status = review_status
        submission.score = int(score) if score else None
        submission.reviewed_at = timezone.now()
        submission.save()
        messages.success(request, "تم تحديث تقييم المشاركة.")

    return redirect("review_submissions", id=submission.competition.id)


@login_required
def announce_results(request, id):
    competition = get_object_or_404(Competition, id=id, organizer=request.user)
    submissions = list(competition.submissions.all())

    if not submissions:
        messages.error(request, "لا توجد مشاركات لإعلان نتائجها.")
        return redirect("review_submissions", id=competition.id)

    highest_score = max((submission.score or 0) for submission in submissions)
    for submission in submissions:
        submission.is_winner = highest_score > 0 and (submission.score or 0) == highest_score
        submission.save(update_fields=["is_winner"])

    competition.status = Competition.Status.RESULTS
    competition.is_active = False
    competition.results_announced_at = timezone.now()
    competition.save(update_fields=["status", "is_active", "results_announced_at"])
    messages.success(request, "تم إعلان نتائج المسابقة.")
    return redirect("competition_detail", id=competition.id)
