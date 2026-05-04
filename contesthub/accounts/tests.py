from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import UserProfile


class AccountsTests(TestCase):
    def test_user_can_sign_up(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "newuser",
                "email": "newuser@example.com",
                "password1": "StrongPass123",
                "password2": "StrongPass123",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_user_can_select_role(self):
        user = User.objects.create_user(username="newuser2", password="StrongPass123")
        self.client.login(username="newuser2", password="StrongPass123")
        response = self.client.post(
            reverse("role_selection"),
            {"role": UserProfile.Role.PARTICIPANT},
        )
        user.refresh_from_db()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(user.profile.role, UserProfile.Role.PARTICIPANT)
