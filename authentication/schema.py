"""
Schémas OpenAPI pour l'application d'authentification.
"""
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiResponse
from drf_spectacular.types import OpenApiTypes


# Schémas pour les endpoints d'authentification

register_schema = extend_schema(
    operation_id='auth_register',
    summary='Enregistrer un nouvel utilisateur',
    description='Crée un nouvel utilisateur avec email, téléphone et mot de passe.',
    tags=['Authentication'],
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'email': {'type': 'string', 'format': 'email'},
                'phone_number': {'type': 'string'},
                'first_name': {'type': 'string'},
                'last_name': {'type': 'string'},
                'password': {'type': 'string', 'format': 'password'},
                'password_confirm': {'type': 'string', 'format': 'password'},
            },
            'required': ['email', 'password', 'password_confirm']
        }
    },
    responses={
        201: OpenApiResponse(
            description='Utilisateur créé avec succès',
            response={
                'type': 'object',
                'properties': {
                    'message': {'type': 'string'},
                    'user': {'type': 'object'},
                    'refresh': {'type': 'string'},
                    'access': {'type': 'string'},
                }
            }
        ),
        400: OpenApiResponse(description='Données invalides'),
    }
)

login_schema = extend_schema(
    operation_id='auth_login',
    summary='Se connecter',
    description='Connecte un utilisateur avec email/téléphone et mot de passe.',
    tags=['Authentication'],
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'login': {'type': 'string', 'description': 'Email ou numéro de téléphone'},
                'password': {'type': 'string', 'format': 'password'},
            },
            'required': ['login', 'password']
        }
    },
    responses={
        200: OpenApiResponse(
            description='Connexion réussie',
            response={
                'type': 'object',
                'properties': {
                    'message': {'type': 'string'},
                    'user': {'type': 'object'},
                    'refresh': {'type': 'string'},
                    'access': {'type': 'string'},
                }
            }
        ),
        400: OpenApiResponse(description='Identifiants invalides'),
    }
)

logout_schema = extend_schema(
    operation_id='auth_logout',
    summary='Se déconnecter',
    description='Déconnecte l\'utilisateur en invalidant le refresh token.',
    tags=['Authentication'],
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'refresh': {'type': 'string'},
            },
            'required': ['refresh']
        }
    },
    responses={
        200: OpenApiResponse(description='Déconnexion réussie'),
        400: OpenApiResponse(description='Token invalide'),
    }
)

get_profile_schema = extend_schema(
    operation_id='auth_get_profile',
    summary='Récupérer le profil utilisateur',
    description='Récupère les informations du profil de l\'utilisateur connecté.',
    tags=['User Profile'],
    responses={
        200: OpenApiResponse(
            description='Profil utilisateur',
            response={
                'type': 'object',
                'properties': {
                    'id': {'type': 'integer'},
                    'email': {'type': 'string'},
                    'phone_number': {'type': 'string'},
                    'first_name': {'type': 'string'},
                    'last_name': {'type': 'string'},
                    'is_email_verified': {'type': 'boolean'},
                    'is_phone_verified': {'type': 'boolean'},
                    'created_at': {'type': 'string', 'format': 'date-time'},
                }
            }
        ),
        401: OpenApiResponse(description='Non authentifié'),
    }
)

update_profile_schema = extend_schema(
    operation_id='auth_update_profile',
    summary='Mettre à jour le profil utilisateur',
    description='Met à jour les informations du profil de l\'utilisateur connecté.',
    tags=['User Profile'],
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'first_name': {'type': 'string'},
                'last_name': {'type': 'string'},
                'phone_number': {'type': 'string'},
            }
        }
    },
    responses={
        200: OpenApiResponse(description='Profil mis à jour'),
        400: OpenApiResponse(description='Données invalides'),
        401: OpenApiResponse(description='Non authentifié'),
    }
)

change_password_schema = extend_schema(
    operation_id='auth_change_password',
    summary='Changer le mot de passe',
    description='Change le mot de passe de l\'utilisateur connecté.',
    tags=['User Profile'],
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'old_password': {'type': 'string', 'format': 'password'},
                'new_password': {'type': 'string', 'format': 'password'},
                'new_password_confirm': {'type': 'string', 'format': 'password'},
            },
            'required': ['old_password', 'new_password', 'new_password_confirm']
        }
    },
    responses={
        200: OpenApiResponse(description='Mot de passe changé'),
        400: OpenApiResponse(description='Données invalides'),
        401: OpenApiResponse(description='Non authentifié'),
    }
)
