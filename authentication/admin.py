from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(BaseUserAdmin):
    """
    Admin personnalisé pour gérer les utilisateurs.
    """
    list_display = ('email', 'phone_number', 'first_name', 'last_name', 'is_active', 'is_email_verified', 'is_phone_verified', 'created_at')
    list_filter = ('is_active', 'is_email_verified', 'is_phone_verified', 'created_at')
    search_fields = ('email', 'phone_number', 'first_name', 'last_name')
    ordering = ('-created_at',)

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'phone_number')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Vérification', {'fields': ('is_email_verified', 'is_phone_verified')}),
        ('Dates', {'fields': ('last_login', 'created_at', 'updated_at')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'phone_number', 'password1', 'password2'),
        }),
    )

    readonly_fields = ('created_at', 'updated_at', 'last_login')
