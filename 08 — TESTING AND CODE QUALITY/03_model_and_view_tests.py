from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class UserModelTests(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="StrongPass123!",
        )

        self.assertEqual(user.username, "testuser")
        self.assertTrue(user.check_password("StrongPass123!"))

    def test_password_is_hashed(self):
        user = User.objects.create_user(
            username="secureuser",
            password="StrongPass123!",
        )

        self.assertNotEqual(user.password, "StrongPass123!")


class ViewTests(TestCase):
    def test_home_page_returns_success(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)