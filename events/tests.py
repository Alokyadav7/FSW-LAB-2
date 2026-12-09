"""Tests for the database-free Cubyc Fest events application."""

from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase, override_settings
from django.urls import reverse

from .views import EVENTS


class EventViewsTests(SimpleTestCase):
    """Test suite verifying event routes, templates, filters, and data constraints."""

    def test_event_list_returns_200_and_uppercase_titles(self):
        response = self.client.get(reverse("event_list"))
        self.assertEqual(response.status_code, 200)
        for event in EVENTS:
            self.assertContains(response, event["title"].upper())

    def test_event_detail_valid_id_returns_200(self):
        response = self.client.get("/event/1/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, EVENTS[0]["title"].upper())
        self.assertContains(response, EVENTS[0]["venue"])
        self.assertContains(response, 'class="ticket ')
        self.assertContains(response, 'class="date-block"')
        self.assertContains(response, 'class="ticket-title"')
        self.assertContains(response, 'mono-text')
        self.assertContains(
            response,
            '<button class="btn btn-primary btn-register" type="button">Register</button>',
            html=True,
        )

    def test_event_detail_missing_id_returns_404_friendly_page(self):
        response = self.client.get("/event/9999/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "Sorry, event 9999 does not exist.", status_code=404)

    def test_seat_badges_appear_on_list_page(self):
        response = self.client.get("/")
        self.assertContains(response, "Sold out")
        self.assertContains(response, "Hurry, only few seats left!")
        self.assertContains(response, "25 seats available")

    def test_sold_out_event_has_disabled_register_on_detail_and_none_on_list(self):
        sold_out_event = next(e for e in EVENTS if e["seats_left"] == 0)

        list_response = self.client.get(reverse("event_list") + f"?q={sold_out_event['title']}")
        self.assertEqual(list_response.status_code, 200)
        self.assertContains(list_response, "Sold out")
        self.assertNotContains(list_response, ">Register<")

        detail_response = self.client.get(reverse("event_detail", args=[sold_out_event["id"]]))
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, "ticket-stamp")
        self.assertContains(detail_response, "Sold out")
        self.assertContains(
            detail_response,
            '<button class="btn btn-primary btn-register" type="button" disabled aria-disabled="true">Register</button>',
            html=True,
        )

    def test_fee_formatting_free_and_paid(self):
        response = self.client.get("/")
        self.assertContains(response, "Free")
        self.assertContains(response, "Rs. 200")

    def test_url_reversing(self):
        self.assertEqual(reverse("event_list"), "/")
        self.assertEqual(reverse("event_detail", args=[1]), "/event/1/")

    def test_search_filter_case_insensitive_and_empty_state(self):
        matched = self.client.get("/?q=codesprint")
        self.assertEqual(matched.status_code, 200)
        self.assertContains(matched, "CODESPRINT 24-HOUR HACKATHON")
        self.assertNotContains(matched, "BATTLE OF THE BANDS")

        empty = self.client.get("/?q=zzzz")
        self.assertEqual(empty.status_code, 200)
        self.assertContains(empty, "No events found")
        self.assertContains(empty, 'class="empty-illustration"')

    def test_no_template_contains_hardcoded_event_link(self):
        templates_dir = Path(settings.BASE_DIR) / "templates"
        template_files = list(templates_dir.rglob("*.html"))
        self.assertTrue(template_files, "Expected at least one template file.")
        for template_path in template_files:
            content = template_path.read_text(encoding="utf-8")
            self.assertNotIn(
                "/event/",
                content,
                f"Hard-coded '/event/' link found in {template_path.name}",
            )

    def test_no_inline_styles_in_templates(self):
        templates_dir = Path(settings.BASE_DIR) / "templates"
        for template_path in templates_dir.rglob("*.html"):
            content = template_path.read_text(encoding="utf-8")
            self.assertNotIn(
                'style="',
                content,
                f"Inline style found in {template_path.name}",
            )

    def test_database_is_disabled(self):
        self.assertEqual(
            settings.DATABASES["default"]["ENGINE"],
            "django.db.backends.dummy",
        )

    @override_settings(DEBUG=False, ALLOWED_HOSTS=["testserver"])
    def test_custom_404_page_when_debug_false(self):
        response = self.client.get("/unknown-route/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "Sorry, that page does not exist.", status_code=404)
        self.assertContains(response, "Cubyc Fest", status_code=404)
