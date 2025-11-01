from rest_framework.exceptions import APIException
from rest_framework import status


class CustomAuthenticationException(APIException):
    """
    Exception personnalisée pour les erreurs d'authentification.
    """
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = 'Erreur d\'authentification.'
    default_code = 'authentication_error'


class InvalidCredentialsException(APIException):
    """
    Exception levée quand les identifiants sont invalides.
    """
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = 'Email/Téléphone ou mot de passe incorrect.'
    default_code = 'invalid_credentials'


class UserAlreadyExistsException(APIException):
    """
    Exception levée quand l'utilisateur existe déjà.
    """
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Cet utilisateur existe déjà.'
    default_code = 'user_already_exists'


class UserNotFoundException(APIException):
    """
    Exception levée quand l'utilisateur n'est pas trouvé.
    """
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'Utilisateur non trouvé.'
    default_code = 'user_not_found'


class InvalidTokenException(APIException):
    """
    Exception levée quand le token est invalide.
    """
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = 'Token invalide ou expiré.'
    default_code = 'invalid_token'
