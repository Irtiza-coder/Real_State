from django.test import TestCase
from django.urls import reverse

from .forms import PropertyForm
from .models import Property, sign_up


class PublicPageTests(TestCase):
    def test_public_pages_render(self):
        for name in ("home", "property", "search", "login", "signup", "base"):
            with self.subTest(url_name=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_base_template_has_responsive_metadata_and_cache_busting(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'name="viewport"')
        self.assertContains(response, "responsive.css?v=20261115")

    def test_unknown_property_returns_404(self):
        response = self.client.get(reverse("detail", args=[999999]))
        self.assertEqual(response.status_code, 404)


class AuthenticationFlowTests(TestCase):
    def setUp(self):
        self.user = sign_up.objects.create(
            fname="Test", lname="User", email="test@example.com",
            password="Strong1!", role="user",
        )

    def test_dashboard_pages_redirect_anonymous_visitors(self):
        names = ("dashbored", "dash_properties", "addproperty", "agency", "agencyproperties", "agentlist")
        for name in names:
            with self.subTest(url_name=name):
                response = self.client.get(reverse(name))
                self.assertRedirects(response, reverse("login"), fetch_redirect_response=False)

    def test_valid_login_sets_session_and_redirects(self):
        response = self.client.post(
            reverse("login"),
            {"email": self.user.email, "password": "Strong1!", "role": "user"},
        )
        self.assertRedirects(response, reverse("dashbored"), fetch_redirect_response=False)
        self.assertEqual(self.client.session["user_id"], self.user.id)


class SearchTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = sign_up.objects.create(
            fname="Owner", lname="Person", email="owner@example.com", password="Strong1!",
        )
        cls.property = Property.objects.create(
            key=cls.user, title="Responsive House", city="Lahore", location="Gulberg III",
            purpose="sale", property_type="house",
            description="A well designed responsive listing.", price=5_000_000,
            bedrooms=3, bathrooms=2, area_size=10, area_unit="marla",
            email="owner@example.com", mobile_no="03001234567",
            video="https://youtu.be/example",
        )

    def test_search_filters_by_location_and_price(self):
        response = self.client.get(reverse("search"), {"location": "Gulberg", "price": "6000000"})
        self.assertIn(self.property, response.context["properties"])

    def test_search_excludes_property_over_price_limit(self):
        response = self.client.get(reverse("search"), {"price": "1000000"})
        self.assertNotIn(self.property, response.context["properties"])


class FormResponsivenessTests(TestCase):
    def test_property_form_does_not_use_fixed_width_widgets(self):
        form = PropertyForm()
        for field_name in ("email", "mobile_no", "area_unit"):
            self.assertNotIn("width", form.fields[field_name].widget.attrs.get("style", ""))
