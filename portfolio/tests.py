
from django.test import TestCase

from .forms import ContactForm


class ContactFormTests(TestCase):

    def test_valid_contact_form(self):
        form = ContactForm(
            data={
                "name": "Juan Dela Cruz",
                "email": "juan@example.com",
                "subject": "Portfolio Inquiry",
                "message": "I would like to discuss a project.",
            }
        )

        self.assertTrue(form.is_valid())

    def test_invalid_email(self):
        form = ContactForm(
            data={
                "name": "Juan Dela Cruz",
                "email": "invalid-email",
                "subject": "Portfolio Inquiry",
                "message": "I would like to discuss a project.",
            }
        )

        self.assertFalse(form.is_valid())

    def test_short_name(self):
        form = ContactForm(
            data={
                "name": "J",
                "email": "juan@example.com",
                "subject": "Portfolio Inquiry",
                "message": "I would like to discuss a project.",
            }
        )

        self.assertFalse(form.is_valid())

    def test_short_subject(self):
        form = ContactForm(
            data={
                "name": "Juan Dela Cruz",
                "email": "juan@example.com",
                "subject": "Hi",
                "message": "I would like to discuss a project.",
            }
        )

        self.assertFalse(form.is_valid())

    def test_short_message(self):
        form = ContactForm(
            data={
                "name": "Juan Dela Cruz",
                "email": "juan@example.com",
                "subject": "Portfolio Inquiry",
                "message": "Hello",
            }
        )

        self.assertFalse(form.is_valid())
