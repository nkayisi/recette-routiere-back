"""
Fixtures pour les tests de l'application d'authentification.
"""
from .models import CustomUser


def create_test_user(email='testuser@example.com', phone_number='+33612345678', password='TestPassword123'):
    """
    Crée un utilisateur de test.
    """
    return CustomUser.objects.create_user(
        email=email,
        phone_number=phone_number,
        password=password,
        first_name='Test',
        last_name='User'
    )


def create_multiple_test_users(count=5):
    """
    Crée plusieurs utilisateurs de test.
    """
    users = []
    for i in range(count):
        user = CustomUser.objects.create_user(
            email=f'testuser{i}@example.com',
            phone_number=f'+3361234567{i}',
            password='TestPassword123',
            first_name=f'Test{i}',
            last_name=f'User{i}'
        )
        users.append(user)
    return users


def create_verified_user(email='verified@example.com', phone_number='+33687654321', password='TestPassword123'):
    """
    Crée un utilisateur de test avec email et téléphone vérifiés.
    """
    user = CustomUser.objects.create_user(
        email=email,
        phone_number=phone_number,
        password=password,
        first_name='Verified',
        last_name='User',
        is_email_verified=True,
        is_phone_verified=True
    )
    return user


def create_superuser(email='admin@example.com', password='AdminPassword123'):
    """
    Crée un superutilisateur de test.
    """
    return CustomUser.objects.create_superuser(
        email=email,
        password=password,
        username=email
    )


def get_test_user_data():
    """
    Retourne les données d'un utilisateur de test.
    """
    return {
        'email': 'testuser@example.com',
        'phone_number': '+33612345678',
        'first_name': 'Test',
        'last_name': 'User',
        'password': 'TestPassword123',
        'password_confirm': 'TestPassword123'
    }


def get_login_data(login='testuser@example.com', password='TestPassword123'):
    """
    Retourne les données de connexion.
    """
    return {
        'login': login,
        'password': password
    }
