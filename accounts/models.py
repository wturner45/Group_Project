
from django.db import models


class OwnerProfile(models.Model):
    """The clinic's client record for a pet owner."""

    name = models.CharField(max_length=100, blank=True, default="")
    email = models.EmailField(blank=True, default="")
    address = models.TextField(max_length=500, blank=True, default="")
    phone = models.CharField(max_length=40, blank=True, default="")

    def __str__(self):
        return self.name


class Pet(models.Model):
    owner = models.ForeignKey(
        OwnerProfile,
        on_delete=models.CASCADE,
        related_name="pets",
    )
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=60)
    sex = models.CharField(max_length=10, blank=True, default="")
    age = models.PositiveIntegerField(blank=True, null=True)
    age_units = models.CharField(
    max_length=10,
    choices=[
            ("months", "Months"),
            ("years", "Years"),
        ],
        blank=True,
        default="",
)

    def __str__(self):
        return self.name


class Appointment(models.Model):
    class VisitReason(models.TextChoices):
        ROUTINE = "routine", "Routine"
        URGENT = "urgent", "Urgent"

    pet = models.ForeignKey(
        Pet,
        on_delete=models.PROTECT,
        related_name="appointments",
    )
    scheduled_at = models.DateTimeField()
    visit_reason = models.CharField(max_length=7, choices=VisitReason.choices)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["scheduled_at"],
                name="unique_appointment_start_time",
            )
        ]

    def __str__(self):
        return f"{self.pet} ({self.get_visit_reason_display()})"
