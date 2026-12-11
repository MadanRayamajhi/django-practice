from django.test import SimpleTestCase
from rest_framework import status
from rest_framework.test import APITestCase


class ApiStatusTests(SimpleTestCase):
    def test_success_status_code(self):
        self.assertEqual(status.HTTP_200_OK, 200)

    def test_not_found_status_code(self):
        self.assertEqual(status.HTTP_404_NOT_FOUND, 404)


class ApiEndpointTests(APITestCase):
    def test_api_root(self):
        from django.urls import reverse

        response = self.client.get(reverse("api-root"))

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )