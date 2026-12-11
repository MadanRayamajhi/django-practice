from unittest.mock import patch
from django.test import SimpleTestCase


def get_welcome_message(username):
    return f"Welcome, {username}!"


def send_notification(message):
    print(message)


class MockingTests(SimpleTestCase):
    def test_welcome_message(self):
        self.assertEqual(
            get_welcome_message("Madan"),
            "Welcome, Madan!",
        )

    @patch(f"{__name__}.send_notification")
    def test_notification_is_called(self, mock_notification):
        send_notification("Test notification")

        mock_notification.assert_called_once_with(
            "Test notification"
        )


class FixtureExampleTests(SimpleTestCase):
    def setUp(self):
        self.username = "testuser"

    def test_username_fixture(self):
        self.assertEqual(self.username, "testuser")