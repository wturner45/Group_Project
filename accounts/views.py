from django.shortcuts import render
from django.utils import timezone

from .availability import available_slots
from .forms import AvailabilityForm, ContactForm


def home(request):
    return render(request, 'index.html')

def services(request):
    return render(request, "services.html")


def about_us(request):
    return render(request, "about_us.html")


def appointments(request):
    now = timezone.now()
    today = timezone.localtime(now, timezone.get_default_timezone()).date()
    selected_date = today
    form = AvailabilityForm(initial={"date": today})
    if "date" in request.GET:
        form = AvailabilityForm(request.GET)
        selected_date = form.cleaned_data["date"] if form.is_valid() else None

    slots = available_slots(selected_date, now=now) if selected_date else []
    return render(
        request,
        "appointments.html",
        {"availability_form": form, "selected_date": selected_date, "slots": slots},
    )


def intake(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            return render(request, 'confirmation.html')

    else:
        form = ContactForm()

    return render(request, 'intake_form.html', {'form': form})
