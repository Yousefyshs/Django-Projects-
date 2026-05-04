from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import UserProfile
from competitions.models import Competition
from .models import Participant, Submission, Suggestion


class ParticipantRegistrationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="organizer", password="pass12345")
        self.user.profile.role = UserProfile.Role.ORGANIZER
        self.user.profile.save()
        self.competition = Competition.objects.create(
            organizer=self.user,
            title="Essay Contest",
            description="Write an essay.",
            conditions="One submission only.",
            rules="Arabic language only.",
            prize="$200",
            prizes="Cash award",
            start_date="2026-03-01",
            end_date="2026-03-20",
            submission_type=Competition.SubmissionType.TEXT,
            status=Competition.Status.ACTIVE,
            is_active=True,
        )
        self.student = User.objects.create_user(username="student", password="pass12345")
        self.student.profile.role = UserProfile.Role.PARTICIPANT
        self.student.profile.save()

    def test_participant_can_register(self):
        response = self.client.post(
            reverse("register_participant", args=[self.competition.id]),
            {"name": "Amina", "email": "amina@example.com"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Participant.objects.filter(email="amina@example.com").exists())

    def test_duplicate_email_for_same_competition_is_rejected(self):
        Participant.objects.create(
            competition=self.competition,
            name="Amina",
            email="amina@example.com",
        )
        response = self.client.post(
            reverse("register_participant", args=[self.competition.id]),
            {"name": "Another Amina", "email": "amina@example.com"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "هذا البريد مسجل بالفعل")

    def test_logged_in_user_can_submit_entry(self):
        self.client.login(username="student", password="pass12345")
        response = self.client.post(
            reverse("submit_entry", args=[self.competition.id]),
            {"submission_text": "My essay submission."},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Submission.objects.filter(
                competition=self.competition,
                participant=self.student,
            ).exists()
        )

    def test_logged_in_user_can_send_suggestion(self):
        self.client.login(username="student", password="pass12345")
        response = self.client.post(
            reverse("suggestion_create"),
            {"content": "Please add notifications."},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Suggestion.objects.filter(user=self.student).exists())

    def test_organizer_can_view_suggestions_management(self):
        self.client.login(username="organizer", password="pass12345")
        response = self.client.get(reverse("suggestions_manage"))
        self.assertEqual(response.status_code, 200)
