from datetime import date, datetime, time
from unittest.mock import patch
from zoneinfo import ZoneInfo
from django.test import TestCase
from django.urls import reverse

from .availability import available_slots
from .models import Appointment, OwnerProfile, Pet


class AppointmentAvailabilityTests(TestCase):
    clinic_zone = ZoneInfo("America/Indiana/Indianapolis")
    monday = date(2027, 1, 11)
    before_opening = datetime(2027, 1, 11, 7, tzinfo=clinic_zone)

    @classmethod
    def setUpTestData(cls):
        owner = OwnerProfile.objects.create(
            name="Test Pet Owner",
            email="owner@example.com",
            address="10 Pet Lane",
            phone="555-0100",
        )
        cls.pet = Pet.objects.create(
            owner=owner,
            name="Pepper",
            species="Cat",
        )

    def book(self, hour, minute):
        return Appointment.objects.create(
            pet=self.pet,
            scheduled_at=datetime.combine(
                self.monday, time(hour, minute), tzinfo=self.clinic_zone
            ),
            visit_reason=Appointment.VisitReason.ROUTINE,
        )

    def test_weekday_and_saturday_hours(self):
        weekday = available_slots(self.monday, now=self.before_opening)
        self.assertEqual(len(weekday), 32)
        self.assertEqual(weekday[0].time(), time(8))
        self.assertEqual(weekday[-1].time(), time(15, 45))
        saturday = available_slots(date(2027, 1, 16), now=self.before_opening)
        self.assertEqual(len(saturday), 12)
        self.assertEqual(saturday[0].time(), time(8))
        self.assertEqual(saturday[-1].time(), time(10, 45))

    def test_sundays_first_saturdays_and_past_dates_have_no_slots(self):
        for closed_date in (date(2027, 1, 10), date(2027, 2, 6), date(2027, 2, 7)):
            with self.subTest(closed_date=closed_date):
                self.assertEqual(available_slots(closed_date, now=self.before_opening), [])

    def test_slots_that_have_started_are_excluded(self):
        now = self.before_opening.replace(hour=8, minute=15, second=1)
        slots = available_slots(self.monday, now=now)
        self.assertEqual(slots[0].time(), time(8, 30))

    def test_bookings_hide_overlapping_times_without_blocking_adjacent_slots(self):
        self.book(9, 0)
        off_grid = self.book(10, 5)
        slots = {slot.time() for slot in available_slots(self.monday, now=self.before_opening)}
        self.assertTrue({time(8, 45), time(9, 15), time(10, 30)} <= slots)
        self.assertTrue({time(9), time(10), time(10, 15)}.isdisjoint(slots))
        off_grid.delete()
        refreshed = available_slots(self.monday, now=self.before_opening)
        self.assertIn(time(10), {slot.time() for slot in refreshed})

    def test_page_displays_available_times_and_validates_date(self):
        self.book(8, 0)
        url = reverse("appointments")
        self.assertContains(self.client.get(reverse("home")), f'href="{url}"')
        with patch("accounts.views.timezone.now", return_value=self.before_opening):
            response = self.client.get(url, {"date": self.monday.isoformat()})
            self.assertContains(response, "8:15 AM")
            self.assertNotContains(response, ">8:00 AM</time>")
            self.assertContains(response, "2027-01-11T08:15:00-05:00")
            self.assertContains(
                self.client.get(url, {"date": "2027-02-06"}),
                "No appointment times are available",
            )
            invalid = self.client.get(url, {"date": "2027-02-30"})
            self.assertFormError(
                invalid.context["availability_form"], "date", "Enter a valid date."
            )
