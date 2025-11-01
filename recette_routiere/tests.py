from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from datetime import date, datetime, timedelta
from .models import Zone, Poste, Recette, Fraude, CheckingReceipt

User = get_user_model()


class ZoneModelTest(TestCase):
    """Tests pour le modèle Zone."""

    def setUp(self):
        self.zone = Zone.objects.create(
            nom='Zone Test',
            code='ZT001',
            description='Description de test',
            localisation='Localisation test'
        )

    def test_zone_creation(self):
        """Test la création d'une zone."""
        self.assertEqual(self.zone.nom, 'Zone Test')
        self.assertEqual(self.zone.code, 'ZT001')
        self.assertIsNotNone(self.zone.created_at)

    def test_zone_str(self):
        """Test la représentation string d'une zone."""
        self.assertEqual(str(self.zone), 'Zone Test (ZT001)')

    def test_zone_unique_code(self):
        """Test l'unicité du code de zone."""
        with self.assertRaises(Exception):
            Zone.objects.create(
                nom='Zone Test 2',
                code='ZT001'
            )


class PosteModelTest(TestCase):
    """Tests pour le modèle Poste."""

    def setUp(self):
        self.zone = Zone.objects.create(
            nom='Zone Test',
            code='ZT001'
        )
        self.user = User.objects.create_user(
            email='responsable@test.com',
            password='testpass123'
        )
        self.poste = Poste.objects.create(
            nom='Poste Test',
            zone=self.zone,
            adresse='123 Rue Test',
            responsable=self.user,
            is_active=True
        )

    def test_poste_creation(self):
        """Test la création d'un poste."""
        self.assertEqual(self.poste.nom, 'Poste Test')
        self.assertEqual(self.poste.zone, self.zone)
        self.assertTrue(self.poste.is_active)

    def test_poste_str(self):
        """Test la représentation string d'un poste."""
        self.assertEqual(str(self.poste), 'Poste Test - Zone Test')

    def test_poste_zone_relationship(self):
        """Test la relation entre poste et zone."""
        self.assertEqual(self.zone.postes.count(), 1)
        self.assertEqual(self.zone.postes.first(), self.poste)


class RecetteModelTest(TestCase):
    """Tests pour le modèle Recette."""

    def setUp(self):
        self.zone = Zone.objects.create(nom='Zone Test', code='ZT001')
        self.poste = Poste.objects.create(nom='Poste Test', zone=self.zone)
        self.user = User.objects.create_user(
            email='agent@test.com',
            password='testpass123'
        )
        self.recette = Recette.objects.create(
            numero='REC001',
            poste=self.poste,
            montant=1000.00,
            date_recette=date.today(),
            type_recette='peage',
            type_engin='voiture',
            categorie_engin='leger',
            usage_engin='personnel',
            agent=self.user
        )

    def test_recette_creation(self):
        """Test la création d'une recette."""
        self.assertEqual(self.recette.numero, 'REC001')
        self.assertEqual(self.recette.montant, 1000.00)
        self.assertEqual(self.recette.type_recette, 'peage')

    def test_recette_str(self):
        """Test la représentation string d'une recette."""
        self.assertEqual(str(self.recette), 'Recette REC001 - 1000.0$')

    def test_recette_poste_relationship(self):
        """Test la relation entre recette et poste."""
        self.assertEqual(self.poste.recettes.count(), 1)
        self.assertEqual(self.poste.recettes.first(), self.recette)


class ZoneAPITest(APITestCase):
    """Tests pour l'API Zone."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@test.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.zone_url = reverse('zone-list')

    def test_create_zone(self):
        """Test la création d'une zone via l'API."""
        data = {
            'nom': 'Zone API Test',
            'code': 'ZAT001',
            'description': 'Description API',
            'localisation': 'Localisation API'
        }
        response = self.client.post(self.zone_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Zone.objects.count(), 1)
        self.assertEqual(Zone.objects.get().nom, 'Zone API Test')

    def test_list_zones(self):
        """Test la récupération de la liste des zones."""
        Zone.objects.create(nom='Zone 1', code='Z001')
        Zone.objects.create(nom='Zone 2', code='Z002')
        response = self.client.get(self.zone_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_retrieve_zone(self):
        """Test la récupération d'une zone spécifique."""
        zone = Zone.objects.create(nom='Zone Test', code='ZT001')
        url = reverse('zone-detail', kwargs={'pk': zone.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['nom'], 'Zone Test')

    def test_update_zone(self):
        """Test la mise à jour d'une zone."""
        zone = Zone.objects.create(nom='Zone Test', code='ZT001')
        url = reverse('zone-detail', kwargs={'pk': zone.pk})
        data = {'nom': 'Zone Updated', 'code': 'ZT001'}
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        zone.refresh_from_db()
        self.assertEqual(zone.nom, 'Zone Updated')

    def test_delete_zone(self):
        """Test la suppression d'une zone."""
        zone = Zone.objects.create(nom='Zone Test', code='ZT001')
        url = reverse('zone-detail', kwargs={'pk': zone.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Zone.objects.count(), 0)

    def test_zone_by_code(self):
        """Test la récupération d'une zone par code."""
        Zone.objects.create(nom='Zone Test', code='ZT001')
        url = reverse('zone-by-code')
        response = self.client.get(url, {'code': 'ZT001'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['nom'], 'Zone Test')


class PosteAPITest(APITestCase):
    """Tests pour l'API Poste."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@test.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.zone = Zone.objects.create(nom='Zone Test', code='ZT001')
        self.poste_url = reverse('poste-list')

    def test_create_poste(self):
        """Test la création d'un poste via l'API."""
        data = {
            'nom': 'Poste API Test',
            'zone': self.zone.id,
            'adresse': '123 Rue API',
            'is_active': True
        }
        response = self.client.post(self.poste_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Poste.objects.count(), 1)

    def test_list_postes(self):
        """Test la récupération de la liste des postes."""
        Poste.objects.create(nom='Poste 1', zone=self.zone)
        Poste.objects.create(nom='Poste 2', zone=self.zone)
        response = self.client.get(self.poste_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_poste_by_zone(self):
        """Test la récupération des postes par zone."""
        Poste.objects.create(nom='Poste 1', zone=self.zone)
        Poste.objects.create(nom='Poste 2', zone=self.zone)
        url = reverse('poste-by-zone')
        response = self.client.get(url, {'zone_id': self.zone.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)


class RecetteAPITest(APITestCase):
    """Tests pour l'API Recette."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@test.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.zone = Zone.objects.create(nom='Zone Test', code='ZT001')
        self.poste = Poste.objects.create(nom='Poste Test', zone=self.zone)
        self.recette_url = reverse('recette-list')

    def test_create_recette(self):
        """Test la création d'une recette via l'API."""
        data = {
            'numero': 'REC001',
            'poste': self.poste.id,
            'montant': '1500.00',
            'date_recette': date.today().isoformat(),
            'type_recette': 'peage',
            'type_engin': 'voiture',
            'categorie_engin': 'leger',
            'usage_engin': 'personnel'
        }
        response = self.client.post(self.recette_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Recette.objects.count(), 1)
        recette = Recette.objects.get()
        self.assertEqual(recette.agent, self.user)

    def test_list_recettes(self):
        """Test la récupération de la liste des recettes."""
        Recette.objects.create(
            numero='REC001',
            poste=self.poste,
            montant=1000,
            date_recette=date.today(),
            type_recette='peage',
            type_engin='voiture',
            categorie_engin='leger',
            usage_engin='personnel'
        )
        response = self.client.get(self.recette_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_recette_by_poste(self):
        """Test la récupération des recettes par poste."""
        Recette.objects.create(
            numero='REC001',
            poste=self.poste,
            montant=1000,
            date_recette=date.today(),
            type_recette='peage',
            type_engin='voiture',
            categorie_engin='leger',
            usage_engin='personnel'
        )
        url = reverse('recette-by-poste')
        response = self.client.get(url, {'poste_id': self.poste.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_recette_by_date_range(self):
        """Test la récupération des recettes par plage de dates."""
        Recette.objects.create(
            numero='REC001',
            poste=self.poste,
            montant=1000,
            date_recette=date.today(),
            type_recette='peage',
            type_engin='voiture',
            categorie_engin='leger',
            usage_engin='personnel'
        )
        url = reverse('recette-by-date-range')
        start_date = (date.today() - timedelta(days=7)).isoformat()
        end_date = (date.today() + timedelta(days=1)).isoformat()
        response = self.client.get(url, {
            'start_date': start_date,
            'end_date': end_date
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class FraudeAPITest(APITestCase):
    """Tests pour l'API Fraude."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@test.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.fraude_url = reverse('fraude-list')

    def test_create_fraude(self):
        """Test la création d'une fraude via l'API."""
        data = {
            'type_fraude': 'faux_recu',
            'description': 'Description de la fraude',
            'severite': 'haute',
            'statut': 'detectee',
            'localisation': 'Localisation test'
        }
        response = self.client.post(self.fraude_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Fraude.objects.count(), 1)
        fraude = Fraude.objects.get()
        self.assertEqual(fraude.detecteur, self.user)

    def test_list_fraudes(self):
        """Test la récupération de la liste des fraudes."""
        Fraude.objects.create(
            type_fraude='faux_recu',
            description='Fraude 1',
            statut='detectee'
        )
        response = self.client.get(self.fraude_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_fraude_by_severite(self):
        """Test la récupération des fraudes par sévérité."""
        Fraude.objects.create(
            type_fraude='faux_recu',
            description='Fraude haute',
            severite='haute',
            statut='detectee'
        )
        Fraude.objects.create(
            type_fraude='corruption',
            description='Fraude basse',
            severite='basse',
            statut='detectee'
        )
        url = reverse('fraude-by-severite')
        response = self.client.get(url, {'severite': 'haute'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_fraude_by_statut(self):
        """Test la récupération des fraudes par statut."""
        Fraude.objects.create(
            type_fraude='faux_recu',
            description='Fraude détectée',
            statut='detectee'
        )
        Fraude.objects.create(
            type_fraude='corruption',
            description='Fraude confirmée',
            statut='confirmee'
        )
        url = reverse('fraude-by-statut')
        response = self.client.get(url, {'statut': 'detectee'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class CheckingReceiptAPITest(APITestCase):
    """Tests pour l'API CheckingReceipt."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@test.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.zone = Zone.objects.create(nom='Zone Test', code='ZT001')
        self.poste = Poste.objects.create(nom='Poste Test', zone=self.zone)
        self.recette = Recette.objects.create(
            numero='REC001',
            poste=self.poste,
            montant=1000,
            date_recette=date.today(),
            type_recette='peage',
            type_engin='voiture',
            categorie_engin='leger',
            usage_engin='personnel'
        )
        self.checking_url = reverse('checking-list')

    def test_create_checking(self):
        """Test la création d'une vérification via l'API."""
        data = {
            'recette': self.recette.id,
            'poste': self.poste.id,
            'notes': 'Vérification test'
        }
        response = self.client.post(self.checking_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CheckingReceipt.objects.count(), 1)
        checking = CheckingReceipt.objects.get()
        self.assertEqual(checking.agent, self.user)

    def test_list_checkings(self):
        """Test la récupération de la liste des vérifications."""
        CheckingReceipt.objects.create(
            recette=self.recette,
            poste=self.poste,
            agent=self.user
        )
        response = self.client.get(self.checking_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_checking_by_recette(self):
        """Test la récupération des vérifications par recette."""
        CheckingReceipt.objects.create(
            recette=self.recette,
            poste=self.poste,
            agent=self.user
        )
        url = reverse('checking-by-recette')
        response = self.client.get(url, {'recette_id': self.recette.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class AuthenticationRequiredTest(APITestCase):
    """Tests pour vérifier que l'authentification est requise."""

    def setUp(self):
        self.client = APIClient()

    def test_zone_list_requires_authentication(self):
        """Test que la liste des zones nécessite l'authentification."""
        url = reverse('zone-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_poste_list_requires_authentication(self):
        """Test que la liste des postes nécessite l'authentification."""
        url = reverse('poste-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_recette_list_requires_authentication(self):
        """Test que la liste des recettes nécessite l'authentification."""
        url = reverse('recette-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_fraude_list_requires_authentication(self):
        """Test que la liste des fraudes nécessite l'authentification."""
        url = reverse('fraude-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
