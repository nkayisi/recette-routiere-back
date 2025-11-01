"""
Configuration spécifique à l'application d'authentification.
"""

# Paramètres de validation des mots de passe
PASSWORD_VALIDATION = {
    'MIN_LENGTH': 8,
    'REQUIRE_UPPERCASE': True,
    'REQUIRE_LOWERCASE': True,
    'REQUIRE_DIGITS': True,
    'REQUIRE_SPECIAL_CHARS': True,
}

# Paramètres de validation des emails
EMAIL_VALIDATION = {
    'VERIFY_ON_REGISTRATION': False,  # Demander la vérification après l'enregistrement
    'RESEND_TIMEOUT': 300,  # Délai en secondes avant de pouvoir renvoyer un email
}

# Paramètres de validation des numéros de téléphone
PHONE_VALIDATION = {
    'VERIFY_ON_REGISTRATION': False,  # Demander la vérification après l'enregistrement
    'RESEND_TIMEOUT': 300,  # Délai en secondes avant de pouvoir renvoyer un SMS
}

# Paramètres de sécurité
SECURITY = {
    'MAX_LOGIN_ATTEMPTS': 5,  # Nombre maximum de tentatives de connexion
    'LOCKOUT_DURATION': 900,  # Durée du verrouillage en secondes (15 minutes)
    'SESSION_TIMEOUT': 3600,  # Durée de la session en secondes (1 heure)
}

# Paramètres de JWT
JWT_SETTINGS = {
    'ACCESS_TOKEN_LIFETIME_MINUTES': 15,
    'REFRESH_TOKEN_LIFETIME_DAYS': 7,
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
}

# Paramètres d'email
EMAIL_SETTINGS = {
    'SENDER_EMAIL': 'noreply@recette-routiere.com',
    'SENDER_NAME': 'Recette Routière',
    'SUPPORT_EMAIL': 'support@recette-routiere.com',
}
