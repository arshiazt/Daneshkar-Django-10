from django.contrib import admin
from accounts.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

# Register your models here.

@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):

    list_display = (
        "phone",
        "is_active",
        "is_staff",
        "is_superuser",
        "created_date",
    )

    list_filter = (
        "is_active",
        "is_staff",
        "is_superuser",
    )

    search_fields = ("phone",)

    ordering = ("-created_date",)

    readonly_fields = (
        "created_date",
        "updated_date",
        "last_login",
    )

    fieldsets = (
        ("اطلاعات کاربر", {
            "fields": ("phone", "password")
        }),

        ("وضعیت دسترسی", {
            "fields": (
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            )
        }),

        ("تاریخ‌ها", {
            "fields": (
                "last_login",
                "created_date",
                "updated_date",
            )
        }),
    )

    add_fieldsets = (
        ("ایجاد کاربر جدید", {
            "classes": ("wide",),
            "fields": (
                "phone",
                "password1",
                "password2",
                "is_active",
                "is_staff",
                "is_superuser",
            ),
        }),
    )

    filter_horizontal = (
        "groups",
        "user_permissions",
    )
