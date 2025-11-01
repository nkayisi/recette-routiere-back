"""
Constantes pour l'application d'authentification.
"""

# Messages de succès
SUCCESS_MESSAGES = {
    'USER_CREATED': 'Utilisateur créé avec succès',
    'LOGIN_SUCCESS': 'Connexion réussie',
    'LOGOUT_SUCCESS': 'Déconnexion réussie',
    'PROFILE_UPDATED': 'Profil mis à jour avec succès',
    'PASSWORD_CHANGED': 'Mot de passe changé avec succès',
    'EMAIL_VERIFIED': 'Email vérifié avec succès',
    'PHONE_VERIFIED': 'Numéro de téléphone vérifié avec succès',
}

# Messages d'erreur
ERROR_MESSAGES = {
    'INVALID_CREDENTIALS': 'Email/Téléphone ou mot de passe incorrect.',
    'USER_NOT_FOUND': 'Utilisateur non trouvé.',
    'USER_ALREADY_EXISTS': 'Cet utilisateur existe déjà.',
    'INVALID_EMAIL': 'Email invalide.',
    'INVALID_PHONE': 'Numéro de téléphone invalide.',
    'PASSWORD_MISMATCH': 'Les mots de passe ne correspondent pas.',
    'INVALID_TOKEN': 'Token invalide ou expiré.',
    'AUTHENTICATION_REQUIRED': 'Authentification requise.',
    'PERMISSION_DENIED': 'Vous n\'avez pas la permission d\'accéder à cette ressource.',
    'USER_INACTIVE': 'Cet utilisateur est désactivé.',
}

# Formats de validation
PHONE_NUMBER_FORMAT = '+33612345678'
EMAIL_FORMAT = 'user@example.com'

# Limites
MIN_PASSWORD_LENGTH = 8
MAX_EMAIL_LENGTH = 254
MAX_PHONE_LENGTH = 20
MAX_NAME_LENGTH = 150

# Tokens
TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 7
