from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from competitions.models import Competition
from .models import Participant


class ParticipantRegistrationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="organizer", password="pass12345")
        self.competition = Competition.objects.create(
            organizer=self.user,
            title="Essay Contest",
            description="Write an essay.",
            conditions="One submission only.",
            prize="$200",
            start_date="2026-03-01",
            end_date="2026-03-20",
            is_active=True,
        )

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
