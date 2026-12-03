from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Post


class PostCategoryTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="seller",
            password="test-password",
        )
        self.client.force_login(self.user)

    def test_category_is_required_when_creating_a_post(self):
        response = self.client.post(
            reverse("post_new"),
            {
                "title": "Desk",
                "zip_code": "12345",
                "price": "25",
                "body": "A sturdy desk",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Post.objects.count(), 0)
        self.assertIn("category", response.context["form"].errors)

    def test_selected_category_is_saved_and_displayed(self):
        response = self.client.post(
            reverse("post_new"),
            {
                "title": "Desk",
                "zip_code": "12345",
                "price": "25",
                "category": "Furniture",
                "body": "A sturdy desk",
            },
        )

        post = Post.objects.get()
        self.assertEqual(post.category, "Furniture")
        self.assertRedirects(response, post.get_absolute_url())
        self.assertContains(self.client.get(post.get_absolute_url()), "Furniture")
        self.assertContains(self.client.get(reverse("home")), "Furniture")
