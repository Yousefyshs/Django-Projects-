from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import UserProfile
from .models import Competition


class CompetitionViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="organizer", password="pass12345")
        self.user.profile.role = UserProfile.Role.ORGANIZER
        self.user.profile.save()
        self.competition = Competition.objects.create(
            organizer=self.user,
            title="Design Challenge",
            description="Create a visual identity.",
            conditions="Open to all students.",
            rules="Submit original work only.",
            prize="$500",
            prizes="First place only.",
            start_date="2026-03-01",
            end_date="2026-03-31",
            submission_type=Competition.SubmissionType.FILE,
            status=Competition.Status.ACTIVE,
            is_active=True,
        )

    def test_competition_list_page_loads(self):
        response = self.client.get(reverse("competition_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Design Challenge")

    def test_logged_in_user_can_create_competition(self):
        self.client.login(username="organizer", password="pass12345")
        response = self.client.post(
            reverse("competition_create"),
            {
                "title": "Code Sprint",
                "description": "Solve coding problems.",
                "conditions": "Teams of two.",
                "rules": "Original solutions only.",
                "submission_type": Competition.SubmissionType.TEXT,
                "prize": "$1000",
                "prizes": "Top 3 teams",
                "start_date": "2026-04-01",
                "end_date": "2026-04-10",
                "status": Competition.Status.ACTIVE,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Competition.objects.filter(title="Code Sprint").exists())

    def test_visitor_dashboard_is_available(self):
        response = self.client.get(reverse("visitor_dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "لوحة الزائر")
