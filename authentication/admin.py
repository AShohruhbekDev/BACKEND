from django.contrib import admin

from .models import Certificate, Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "country", "interest_field")
    search_fields = ("user__username", "country")


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("user", "kind", "score", "issued_on")
    list_filter = ("kind",)
    search_fields = ("user__username",)
