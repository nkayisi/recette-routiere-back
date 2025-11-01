from django_filters import rest_framework as filters
from .models import CustomUser


class CustomUserFilter(filters.FilterSet):
    """
    Filtre personnalisé pour les utilisateurs.
    """
    email = filters.CharFilter(field_name='email', lookup_expr='icontains')
    phone_number = filters.CharFilter(field_name='phone_number', lookup_expr='icontains')
    first_name = filters.CharFilter(field_name='first_name', lookup_expr='icontains')
    last_name = filters.CharFilter(field_name='last_name', lookup_expr='icontains')
    is_active = filters.BooleanFilter(field_name='is_active')
    is_email_verified = filters.BooleanFilter(field_name='is_email_verified')
    is_phone_verified = filters.BooleanFilter(field_name='is_phone_verified')
    created_at = filters.DateTimeFromToRangeFilter(field_name='created_at')

    class Meta:
        model = CustomUser
        fields = ['email', 'phone_number', 'first_name', 'last_name', 'is_active', 'is_email_verified', 'is_phone_verified', 'created_at']
