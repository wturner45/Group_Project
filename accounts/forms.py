from django import forms


class AvailabilityForm(forms.Form):
    date = forms.DateField(
        label="Appointment date",
        input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
    )


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="Your Name")
    email = forms.EmailField(label="Email Address")
    pet_name = forms.CharField(max_length=100, label="Pet's Name")
    pet_type = forms.CharField(
        max_length=50,
        label="What type of pet do you have?"
    )
    pet_sex = forms.ChoiceField(
        choices=[
            ("male", "Male"),
            ("female", "Female"),
        ],
        label="What is your pet's sex?"
    )
    pet_age = forms.IntegerField(
        min_value=0,
        label="How old is your pet?"
    )
    age_units = forms.ChoiceField(
        choices=[
            ("months", "Months"),
            ("years", "Years"),
        ],
        label="Years or months"
    )
    #Add question for appointment typed (routine or urgent)
    visit_reason = forms.ChoiceField(
    choices=[
        ("routine", "Routine"),
        ("urgent", "Urgent"),
    ],
    label="Reason for Visit"
)
    #<!--add conditional if statement for urgent choice-->#
