from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser, Prodotto, Categoria


class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser

    list_display = ["email", "is_staff", "is_superuser"]

    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Permessi", {"fields": ("is_staff", "is_superuser", "is_active")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("toggle",),
            "fields": ("email", "password", "is_staff", "is_superuser"),
        }),
    )


admin.site.register(Prodotto)
admin.site.register(Categoria)
admin.site.register(CustomUser, CustomUserAdmin)
