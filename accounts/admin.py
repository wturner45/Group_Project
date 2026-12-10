from django.contrib import admin

from .models import Appointment, OwnerProfile, Pet


admin.site.register(OwnerProfile)
admin.site.register(Pet)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("pet", "scheduled_at", "visit_reason")
    ordering = ("scheduled_at",)
