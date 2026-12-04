from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class PortfolioTests(TestCase):
    def test_home_page(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Emel C. Rosas")

    def test_contact_submission(self):
        response = self.client.post(
            reverse("home"),
            {
                "name": "Test Visitor",
                "email": "visitor@example.com",
                "message": "Hello from a portfolio test.",
            },
        )
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(ContactMessage.objects.count(), 1)
        message = ContactMessage.objects.get()
        self.assertEqual(message.name, "Test Visitor")
