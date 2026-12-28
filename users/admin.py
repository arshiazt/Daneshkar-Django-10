from django.contrib import admin
from .models import Profile

# Register your models here.

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "first_name",
        "last_name",
        "city",
        "created_date",
    )

    list_filter = (
        "city",
        "created_date",
    )

    search_fields = (
        "user__phone",
        "first_name",
        "last_name",
        "city",
    )

    ordering = ("-created_date",)

    readonly_fields = (
        "created_date",
        "updated_date",
    )

    fieldsets = (
        ("اطلاعات کاربر", {
            "fields": (
                "user",
                "first_name",
                "last_name",
                "city",
            )
        }),

        ("اطلاعات تکمیلی", {
            "fields": (
                "descriptions",
                "github_link",
                "linkedin_link",
            )
        }),

        ("تاریخ‌ها", {
            "fields": (
                "created_date",
                "updated_date",
            )
        }),
    )