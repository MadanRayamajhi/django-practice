import factory
from django.contrib.auth import get_user_model
from django.test import TestCase

User = get_user_model()


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    username = factory.Sequence(
        lambda number: f"testuser{number}"
    )

    email = factory.LazyAttribute(
        lambda user: f"{user.username}@example.com"
    )

    password = factory.PostGenerationMethodCall(
        "set_password",
        "TestPassword123!",
    )


class UserFactoryTests(TestCase):
    def test_factory_creates_user(self):
        user = UserFactory()

        self.assertIsNotNone(user.pk)
        self.assertTrue(
            user.check_password("TestPassword123!")
        )