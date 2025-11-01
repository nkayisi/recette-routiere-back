from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import CustomUser


class UserRegistrationTestCase(TestCase):
    """
    Tests pour l'enregistrement d'utilisateurs.
    """
    def setUp(self):
        self.client = APIClient()
        self.register_url = '/api/auth/register/'

    def test_user_registration_success(self):
        """Test l'enregistrement réussi d'un utilisateur."""
        data = {
            'email': 'test@example.com',
            'phone_number': '+33612345678',
            'first_name': 'John',
            'last_name': 'Doe',
            'password': 'TestPassword123',
            'password_confirm': 'TestPassword123'
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_user_registration_password_mismatch(self):
        """Test que les mots de passe qui ne correspondent pas sont rejetés."""
        data = {
            'email': 'test@example.com',
            'phone_number': '+33612345678',
            'first_name': 'John',
            'last_name': 'Doe',
            'password': 'TestPassword123',
            'password_confirm': 'DifferentPassword'
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_user_registration_duplicate_email(self):
        """Test que les emails en doublon sont rejetés."""
        CustomUser.objects.create_user(
            email='test@example.com',
            password='TestPassword123'
        )
        data = {
            'email': 'test@example.com',
            'phone_number': '+33612345678',
            'password': 'TestPassword123',
            'password_confirm': 'TestPassword123'
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class UserLoginTestCase(TestCase):
    """
    Tests pour la connexion d'utilisateurs.
    """
    def setUp(self):
        self.client = APIClient()
        self.login_url = '/api/auth/login/'
        self.user = CustomUser.objects.create_user(
            email='test@example.com',
            phone_number='+33612345678',
            password='TestPassword123'
        )

    def test_login_with_email(self):
        """Test la connexion avec email."""
        data = {
            'login': 'test@example.com',
            'password': 'TestPassword123'
        }
        response = self.client.post(self.login_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_login_with_phone(self):
        """Test la connexion avec numéro de téléphone."""
        data = {
            'login': '+33612345678',
            'password': 'TestPassword123'
        }
        response = self.client.post(self.login_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_login_invalid_password(self):
        """Test la connexion avec mot de passe incorrect."""
        data = {
            'login': 'test@example.com',
            'password': 'WrongPassword'
        }
        response = self.client.post(self.login_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_login_nonexistent_user(self):
        """Test la connexion avec un utilisateur inexistant."""
        data = {
            'login': 'nonexistent@example.com',
            'password': 'TestPassword123'
        }
        response = self.client.post(self.login_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
