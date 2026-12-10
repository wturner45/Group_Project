from django.contrib import admin
from django.urls import path

from accounts import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("appointments.html", views.appointments, name="appointments"),
    path("intake/", views.intake, name="intake"),
]
