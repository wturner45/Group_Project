from datetime import datetime, time, timedelta

from django.utils import timezone

from .models import Appointment


SLOT_DURATION = timedelta(minutes=15)


def available_slots(day, *, now=None):
    """Return available slot starts in the clinic's local time."""
    clinic_zone = timezone.get_default_timezone()
    local_now = timezone.localtime(now if now is not None else timezone.now(), clinic_zone)
    weekday = day.weekday()
    if day < local_now.date() or weekday == 6 or (weekday == 5 and day.day <= 7):
        return []

    opening = datetime.combine(day, time(8), tzinfo=clinic_zone)
    closing_hour = 11 if weekday == 5 else 16
    closing = datetime.combine(day, time(closing_hour), tzinfo=clinic_zone)
    if local_now >= closing:
        return []

    booked_starts = list(
        Appointment.objects.filter(
            scheduled_at__gt=opening - SLOT_DURATION,
            scheduled_at__lt=closing,
        ).values_list("scheduled_at", flat=True)
    )

    slots = []
    start = opening
    while start < closing:
        end = start + SLOT_DURATION
        if start >= local_now and not any(
            start - SLOT_DURATION < booked < end for booked in booked_starts
        ):
            slots.append(start)
        start = end
    return slots
