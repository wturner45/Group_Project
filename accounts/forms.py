
from django import forms


class AvailabilityForm(forms.Form):
    date = forms.DateField(
        label="Appointment date",
        input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(
            format="%Y-%m-%d",
            attrs={"type": "date"},
        ),
    )


class ContactForm(forms.Form):
    # Owner information
    name = forms.CharField(
        max_length=100,
        label="Your Name",
    )
    email = forms.EmailField(
        label="Email Address",
    )
    address = forms.CharField(
        max_length=500,
        label="Street Address",
        widget=forms.Textarea(attrs={"rows": 2}),
    )
    phone = forms.CharField(
        max_length=40,
        label="Phone Number",
    )

    # Pet information
    pet_name = forms.CharField(
        max_length=100,
        label="Pet's Name",
    )
    pet_type = forms.CharField(
        max_length=60,
        label="What type of pet do you have?",
    )
    pet_sex = forms.ChoiceField(
        choices=[
            ("male", "Male"),
            ("female", "Female"),
        ],
        label="What is your pet's sex?",
    )
    pet_age = forms.IntegerField(
        min_value=0,
        label="How old is your pet?",
    )
    age_units = forms.ChoiceField(
        choices=[
            ("months", "Months"),
            ("years", "Years"),
        ],
        label="Age units",
    )

    # Appointment information
    visit_reason = forms.ChoiceField(
        choices=[
            ("routine", "Routine"),
            ("urgent", "Urgent"),
        ],
        label="Reason for Visit",
    )
