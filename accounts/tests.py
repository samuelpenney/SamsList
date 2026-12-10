from django.test import TestCase

from .forms import CustomUserCreationForm


class SignUpFormTests(TestCase):
    data = {
        "first_name": "Sam",
        "last_name": "Smith",
        "username": "sam",
        "email": "sam@example.com",
        "zip": "59801",
        "phone": "406-555-0123",
        "password1": "a-Strong-pass-123",
        "password2": "a-Strong-pass-123",
    }

    def test_saves_names(self):
        user = CustomUserCreationForm(self.data).save()
        self.assertEqual(user.get_full_name(), "Sam Smith")
        self.assertEqual((user.zip, user.phone), (59801, "406-555-0123"))

    def test_names_required(self):
        form = CustomUserCreationForm({**self.data, "first_name": "", "last_name": ""})
        self.assertFalse(form.is_valid())
        self.assertIn("first_name", form.errors)
        self.assertIn("last_name", form.errors)
