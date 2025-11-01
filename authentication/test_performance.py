import time
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import CustomUser


class AuthenticationPerformanceTestCase(TestCase):
    """
    Tests de performance pour l'application d'authentification.
    """
    def setUp(self):
        self.client = APIClient()
        self.register_url = '/api/auth/register/'
        self.login_url = '/api/auth/login/'

    def test_registration_performance(self):
        """Test la performance de l'enregistrement."""
        data = {
            'email': 'testuser@example.com',
            'phone_number': '+33612345678',
            'first_name': 'Test',
            'last_name': 'User',
            'password': 'TestPassword123',
            'password_confirm': 'TestPassword123'
        }

        start_time = time.time()
        response = self.client.post(self.register_url, data)
        end_time = time.time()

        execution_time = end_time - start_time
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertLess(execution_time, 1.0, f"Registration took {execution_time}s, expected < 1s")

    def test_login_performance(self):
        """Test la performance de la connexion."""
        # Créer un utilisateur
        user = CustomUser.objects.create_user(
            email='testuser@example.com',
            phone_number='+33612345678',
            password='TestPassword123'
        )

        data = {
            'login': 'testuser@example.com',
            'password': 'TestPassword123'
        }

        start_time = time.time()
        response = self.client.post(self.login_url, data)
        end_time = time.time()

        execution_time = end_time - start_time
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertLess(execution_time, 1.0, f"Login took {execution_time}s, expected < 1s")

    def test_bulk_registration_performance(self):
        """Test la performance de l'enregistrement en masse."""
        start_time = time.time()

        for i in range(10):
            data = {
                'email': f'testuser{i}@example.com',
                'phone_number': f'+3361234567{i}',
                'first_name': 'Test',
                'last_name': f'User{i}',
                'password': 'TestPassword123',
                'password_confirm': 'TestPassword123'
            }
            response = self.client.post(self.register_url, data)
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        end_time = time.time()
        execution_time = end_time - start_time
        avg_time = execution_time / 10

        self.assertLess(avg_time, 1.0, f"Average registration took {avg_time}s, expected < 1s")
