import re
from django.core.exceptions import ValidationError


def validate_phone_number(phone_number):
    """
    Valide un numéro de téléphone au format international.
    Accepte les formats: +33612345678, +33 6 12 34 56 78, etc.
    """
    if not phone_number:
        return True

    # Regex pour valider les numéros de téléphone internationaux
    pattern = r'^\+?[1-9]\d{1,14}$'
    if not re.match(pattern, phone_number.replace(' ', '')):
        raise ValidationError('Numéro de téléphone invalide. Utilisez le format international (ex: +33612345678).')
    return True


def normalize_phone_number(phone_number):
    """
    Normalise un numéro de téléphone en supprimant les espaces et tirets.
    """
    if not phone_number:
        return phone_number
    return phone_number.replace(' ', '').replace('-', '')


def is_email(login):
    """
    Vérifie si la chaîne est un email.
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, login))


def is_phone_number(login):
    """
    Vérifie si la chaîne est un numéro de téléphone.
    """
    pattern = r'^\+?[1-9]\d{1,14}$'
    return bool(re.match(pattern, login.replace(' ', '')))


def get_user_by_login(login):
    """
    Récupère un utilisateur par email ou numéro de téléphone.
    """
    from .models import CustomUser

    if is_email(login):
        try:
            return CustomUser.objects.get(email=login)
        except CustomUser.DoesNotExist:
            return None
    elif is_phone_number(login):
        try:
            return CustomUser.objects.get(phone_number=normalize_phone_number(login))
        except CustomUser.DoesNotExist:
            return None
    return None
