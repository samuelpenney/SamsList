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


class HomeFilterTests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(username="seller", password="pw")
        make = lambda title, price, category, zip_code: Post.objects.create(
            title=title, author=user, price=price, category=category, zip_code=zip_code, body="x"
        )
        make("Desk", 40, "Furniture", "80401")
        make("Lamp", 10, "Household", "80202")
        make("Bike", 150, "Bikes", "80401")

    def titles(self, **params):
        response = self.client.get(reverse("home"), params)
        return sorted(p.title for p in response.context["posts"])

    def test_filters(self):
        self.assertEqual(self.titles(), ["Bike", "Desk", "Lamp"])
        self.assertEqual(self.titles(category="Furniture"), ["Desk"])
        self.assertEqual(self.titles(min_price="20", max_price="100"), ["Desk"])
        # 80215 is a different zip in the same county (Jefferson, CO) as 80401
        self.assertEqual(self.titles(zip="80215"), ["Bike", "Desk"])
        self.assertEqual(self.titles(q="lamp", zip="80202"), ["Lamp"])

    def test_bad_price_is_ignored(self):
        self.assertEqual(self.titles(min_price="abc", max_price="-5"), ["Bike", "Desk", "Lamp"])

    def test_bad_zip_is_ignored_and_unknown_zip_matches_nothing(self):
        self.assertEqual(self.titles(zip="abc"), ["Bike", "Desk", "Lamp"])
        self.assertEqual(self.titles(zip="00000"), [])

    def test_no_match_shows_message(self):
        self.assertContains(self.client.get(reverse("home"), {"q": "nothing"}), "No listings match")

    def test_price_slider_spans_listed_prices(self):
        response = self.client.get(reverse("home"), {"min_price": "20", "category": "Bikes"})
        self.assertEqual(response.context["price_ceiling"], 150)
        self.assertEqual((response.context["price_min"], response.context["price_max"]), (20, 150))
        self.assertEqual(response.context["filter_count"], 2)
        self.assertContains(response, 'name="min_price" aria-label="Minimum price" min="0" max="150" value="20"')
