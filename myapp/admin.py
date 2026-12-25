from django.contrib import admin

from .models import Field, Ranking, University


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "international_grant", "acceptance_rate")
    list_filter = ("country", "international_grant")
    search_fields = ("name", "country")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Field)
class FieldAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Ranking)
class RankingAdmin(admin.ModelAdmin):
    list_display = ("field", "rank", "university")
    list_filter = ("field",)
    list_editable = ("rank",)
    ordering = ("field", "rank")
