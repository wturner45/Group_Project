
from datetime import datetime

from django.db import IntegrityError, transaction
from django.shortcuts import render, redirect
from django.utils import timezone

from .availability import available_slots
from .forms import AvailabilityForm, ContactForm
from .models import OwnerProfile, Pet, Appointment


def home(request):
    return render(request, "index.html")


def services(request):
    return render(request, "services.html")


def about_us(request):
    return render(request, "about_us.html")


def appointments(request):
    now = timezone.now()
    today = timezone.localtime(now).date()
    selected_date = today
    form = AvailabilityForm(initial={"date": today})

    if "date" in request.GET:
        form = AvailabilityForm(request.GET)
        selected_date = form.cleaned_data["date"] if form.is_valid() else None

    slots = available_slots(selected_date, now=now) if selected_date else []

    return render(
        request,
        "appointments.html",
        {
            "availability_form": form,
            "selected_date": selected_date,
            "slots": slots,
        },
    )


def book_appointment(request):
    date_string = request.GET.get("date") or request.POST.get("date")
    time_string = request.GET.get("time") or request.POST.get("time")

    try:
        selected_date = datetime.strptime(date_string, "%Y-%m-%d").date()
        selected_time = datetime.strptime(time_string, "%H:%M").time()
    except (ValueError, TypeError):
        return redirect("appointments")

    clinic_zone = timezone.get_default_timezone()
    selected_datetime = timezone.make_aware(
        datetime.combine(selected_date, selected_time),
        clinic_zone,
    )

    slots = available_slots(selected_date)

    if selected_datetime not in slots:
        return render(
            request,
            "booking_unavailable.html",
            {"selected_date": selected_date},
        )

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    # Check availability immediately before creating records.
                    if selected_datetime not in available_slots(selected_date):
                        return render(
                            request,
                            "booking_unavailable.html",
                            {"selected_date": selected_date},
                        )

                    owner = OwnerProfile.objects.create(
                        name=form.cleaned_data["name"],
                        email=form.cleaned_data["email"],
                        address=form.cleaned_data["address"],
                        phone=form.cleaned_data["phone"],
                    )

                    pet = Pet.objects.create(
                        owner=owner,
                        name=form.cleaned_data["pet_name"],
                        species=form.cleaned_data["pet_type"],
                        sex=form.cleaned_data["pet_sex"],
                        age=form.cleaned_data["pet_age"],
                        age_units=form.cleaned_data["age_units"],
                    )

                    appointment = Appointment.objects.create(
                        pet=pet,
                        scheduled_at=selected_datetime,
                        visit_reason=form.cleaned_data["visit_reason"],
                    )

            except IntegrityError:
                return render(
                    request,
                    "booking_unavailable.html",
                    {"selected_date": selected_date},
                )

            return render(
                request,
                "confirmation.html",
                {"appointment": appointment},
            )
    else:
        form = ContactForm()

    return render(
        request,
        "intake_form.html",
        {
            "form": form,
            "selected_date": selected_date,
            "selected_time": selected_time,
        },
    )


def intake(request):
    return redirect("appointments")
