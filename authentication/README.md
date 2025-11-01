# Application d'Authentification

Application Django REST Framework pour gérer l'authentification avec JWT, support email et téléphone.

## Fonctionnalités

- ✅ Enregistrement d'utilisateurs avec email et numéro de téléphone
- ✅ Connexion par email ou numéro de téléphone
- ✅ Authentification JWT avec tokens d'accès et de rafraîchissement
- ✅ Gestion de profil utilisateur
- ✅ Changement de mot de passe
- ✅ Vérification email et téléphone
- ✅ Permissions personnalisées
- ✅ Validateurs personnalisés
- ✅ Tests unitaires et d'intégration
- ✅ Documentation complète des endpoints

## Installation

### 1. Installer les dépendances

```bash
pip3 install -r requirements.txt
```

### 2. Appliquer les migrations

```bash
cd backend
python manage.py migrate
```

### 3. Créer un superutilisateur (optionnel)

```bash
python manage.py createsuperuser
```

### 4. Créer des utilisateurs de test (optionnel)

```bash
python manage.py create_test_users --count 5
```

## Endpoints

### Authentification

- `POST /api/auth/register/` - Enregistrement
- `POST /api/auth/login/` - Connexion
- `POST /api/auth/logout/` - Déconnexion
- `POST /api/auth/token/refresh/` - Rafraîchir le token

### Profil Utilisateur

- `GET /api/auth/profile/` - Récupérer le profil
- `PUT/PATCH /api/auth/profile/update/` - Mettre à jour le profil
- `POST /api/auth/change-password/` - Changer le mot de passe

Pour la documentation complète, consultez `ENDPOINTS.md`.

## Modèle Utilisateur

Le modèle `CustomUser` hérite de `AbstractUser` et ajoute:

```python
class CustomUser(AbstractUser):
    email = EmailField(unique=True)
    phone_number = CharField(unique=True, blank=True, null=True)
    is_phone_verified = BooleanField(default=False)
    is_email_verified = BooleanField(default=False)
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
```

## Utilisation

### Enregistrement

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "phone_number": "+33612345678",
    "first_name": "John",
    "last_name": "Doe",
    "password": "SecurePassword123",
    "password_confirm": "SecurePassword123"
  }'
```

### Connexion

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "login": "user@example.com",
    "password": "SecurePassword123"
  }'
```

### Accès aux Ressources Protégées

```bash
curl -X GET http://localhost:8000/api/auth/profile/ \
  -H "Authorization: Bearer <access_token>"
```

## Tests

### Exécuter tous les tests

```bash
python manage.py test authentication
```

### Exécuter les tests unitaires

```bash
python manage.py test authentication.tests
```

### Exécuter les tests d'intégration

```bash
python manage.py test authentication.test_integration
```

### Exécuter les tests de performance

```bash
python manage.py test authentication.test_performance
```

## Structure du Projet

```
authentication/
├── models.py                    # Modèles de données
├── serializers.py               # Sérialiseurs DRF
├── views.py                     # Vues API
├── urls.py                      # Routes
├── admin.py                     # Interface admin
├── permissions.py               # Permissions personnalisées
├── validators.py                # Validateurs personnalisés
├── utils.py                     # Fonctions utilitaires
├── decorators.py                # Décorateurs personnalisés
├── exceptions.py                # Exceptions personnalisées
├── constants.py                 # Constantes
├── responses.py                 # Réponses personnalisées
├── signals.py                   # Signaux Django
├── middleware.py                # Middleware personnalisé
├── tasks.py                     # Tâches Celery
├── logging_config.py            # Configuration des logs
├── filters.py                   # Filtres personnalisés
├── fixtures.py                  # Fixtures de test
├── schema.py                    # Schémas OpenAPI
├── settings.py                  # Configuration de l'app
├── tests.py                     # Tests unitaires
├── test_integration.py          # Tests d'intégration
├── test_performance.py          # Tests de performance
├── migrations/                  # Migrations de base de données
├── management/                  # Commandes de gestion
├── ENDPOINTS.md                 # Documentation des endpoints
├── DEVELOPMENT.md               # Guide de développement
└── README.md                    # Ce fichier
```

## Configuration

### Paramètres JWT

Les paramètres JWT sont configurés dans `core/settings.py`:

```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=15),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
}
```

### Paramètres REST Framework

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
}
```

## Permissions

- `IsAuthenticatedUser` - Vérifier que l'utilisateur est authentifié
- `IsEmailVerified` - Vérifier que l'email est vérifié
- `IsPhoneVerified` - Vérifier que le téléphone est vérifié
- `IsOwnerOrReadOnly` - Vérifier que l'utilisateur est propriétaire

## Validateurs

- `validate_strong_password` - Valider la force du mot de passe
- `validate_email_format` - Valider le format de l'email
- `validate_phone_number_format` - Valider le format du téléphone
- `validate_username_format` - Valider le format du nom d'utilisateur

## Décorateurs

- `@rate_limit` - Limiter le nombre de requêtes
- `@log_action` - Enregistrer les actions
- `@require_email_verified` - Vérifier que l'email est vérifié
- `@require_phone_verified` - Vérifier que le téléphone est vérifié

## Signaux

- `send_welcome_email` - Envoyer un email de bienvenue après l'enregistrement
- `log_user_creation` - Enregistrer la création d'un nouvel utilisateur

## Middleware

- `AuthenticationMiddleware` - Enregistrer les requêtes d'authentification
- `ErrorHandlingMiddleware` - Gérer les exceptions non gérées

## Logging

Les logs sont enregistrés dans `authentication.log`:

```python
from authentication.logging_config import logger

logger.info("Message d'information")
logger.warning("Message d'avertissement")
logger.error("Message d'erreur")
```

## Dépannage

### Erreur: "AUTH_USER_MODEL"
Assurez-vous que `authentication` est dans `INSTALLED_APPS`.

### Erreur: "No such table"
Exécutez les migrations: `python manage.py migrate`

### Erreur: "Token invalide"
Vérifiez que le token n'a pas expiré et que le format est correct.

## Ressources

- [Django REST Framework](https://www.django-rest-framework.org/)
- [djangorestframework-simplejwt](https://django-rest-framework-simplejwt.readthedocs.io/)
- [Django Documentation](https://docs.djangoproject.com/)

## Licence

Ce projet est sous licence MIT.
