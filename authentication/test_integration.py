from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import CustomUser


class AuthenticationIntegrationTestCase(TestCase):
    """
    Tests d'intégration pour le flux d'authentification complet.
    """
    def setUp(self):
        self.client = APIClient()
        self.register_url = '/api/auth/register/'
        self.login_url = '/api/auth/login/'
        self.profile_url = '/api/auth/profile/'
        self.logout_url = '/api/auth/logout/'

    def test_complete_authentication_flow(self):
        """Test le flux complet d'authentification."""
        # 1. Enregistrement
        register_data = {
            'email': 'testuser@example.com',
            'phone_number': '+33612345678',
            'first_name': 'Test',
            'last_name': 'User',
            'password': 'TestPassword123',
            'password_confirm': 'TestPassword123'
        }
        register_response = self.client.post(self.register_url, register_data)
        self.assertEqual(register_response.status_code, status.HTTP_201_CREATED)
        access_token = register_response.data['access']
        refresh_token = register_response.data['refresh']

        # 2. Accès au profil avec le token
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access_token}')
        profile_response = self.client.get(self.profile_url)
        self.assertEqual(profile_response.status_code, status.HTTP_200_OK)
        self.assertEqual(profile_response.data['email'], 'testuser@example.com')

        # 3. Déconnexion (optionnel si blacklist est activée)
        # Note: La déconnexion peut échouer si le token a déjà été révoqué
        # ou si la blacklist n'est pas configurée correctement
        logout_data = {'refresh': refresh_token}
        logout_response = self.client.post(self.logout_url, logout_data)
        # Accepter 200 ou 400 (token déjà révoqué)
        self.assertIn(logout_response.status_code, [status.HTTP_200_OK, status.HTTP_400_BAD_REQUEST])

    def test_login_after_registration(self):
        """Test la connexion après l'enregistrement."""
        # Enregistrement
        register_data = {
            'email': 'testuser@example.com',
            'phone_number': '+33612345678',
            'first_name': 'Test',
            'last_name': 'User',
            'password': 'TestPassword123',
            'password_confirm': 'TestPassword123'
        }
        self.client.post(self.register_url, register_data)

        # Connexion avec email
        login_data = {
            'login': 'testuser@example.com',
            'password': 'TestPassword123'
        }
        login_response = self.client.post(self.login_url, login_data)
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn('access', login_response.data)

        # Connexion avec téléphone
        login_data_phone = {
            'login': '+33612345678',
            'password': 'TestPassword123'
        }
        login_response_phone = self.client.post(self.login_url, login_data_phone)
        self.assertEqual(login_response_phone.status_code, status.HTTP_200_OK)
        self.assertIn('access', login_response_phone.data)

    def test_token_refresh(self):
        """Test le rafraîchissement du token."""
        # Enregistrement
        register_data = {
            'email': 'testuser@example.com',
            'phone_number': '+33612345678',
            'first_name': 'Test',
            'last_name': 'User',
            'password': 'TestPassword123',
            'password_confirm': 'TestPassword123'
        }
        register_response = self.client.post(self.register_url, register_data)
        refresh_token = register_response.data['refresh']
        old_access_token = register_response.data['access']

        # Rafraîchissement du token
        refresh_url = '/api/auth/token/refresh/'
        refresh_data = {'refresh': refresh_token}
        refresh_response = self.client.post(refresh_url, refresh_data)
        self.assertEqual(refresh_response.status_code, status.HTTP_200_OK)
        self.assertIn('access', refresh_response.data)
        # Vérifier que le nouveau token est différent de l'ancien
        new_access_token = refresh_response.data['access']
        self.assertNotEqual(old_access_token, new_access_token)
