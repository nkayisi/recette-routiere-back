from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
import re


def validate_strong_password(password):
    """
    Valide que le mot de passe est suffisamment fort.
    Doit contenir au moins:
    - 8 caractères
    - 1 lettre majuscule
    - 1 lettre minuscule
    - 1 chiffre
    - 1 caractère spécial
    """
    if len(password) < 8:
        raise ValidationError('Le mot de passe doit contenir au moins 8 caractères.')

    if not re.search(r'[A-Z]', password):
        raise ValidationError('Le mot de passe doit contenir au moins une lettre majuscule.')

    if not re.search(r'[a-z]', password):
        raise ValidationError('Le mot de passe doit contenir au moins une lettre minuscule.')

    if not re.search(r'[0-9]', password):
        raise ValidationError('Le mot de passe doit contenir au moins un chiffre.')

    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        raise ValidationError('Le mot de passe doit contenir au moins un caractère spécial.')


def validate_email_format(email):
    """
    Valide le format d'un email.
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        raise ValidationError('Format d\'email invalide.')


def validate_phone_number_format(phone_number):
    """
    Valide le format d'un numéro de téléphone international.
    """
    if not phone_number:
        return

    pattern = r'^\+?[1-9]\d{1,14}$'
    if not re.match(pattern, phone_number.replace(' ', '')):
        raise ValidationError('Format de numéro de téléphone invalide. Utilisez le format international (ex: +33612345678).')


def validate_username_format(username):
    """
    Valide le format d'un nom d'utilisateur.
    """
    pattern = r'^[a-zA-Z0-9_-]{3,30}$'
    if not re.match(pattern, username):
        raise ValidationError('Le nom d\'utilisateur doit contenir entre 3 et 30 caractères (lettres, chiffres, tirets et underscores uniquement).')
