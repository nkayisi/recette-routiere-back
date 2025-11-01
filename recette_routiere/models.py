from typing import TYPE_CHECKING
from django.db import models
from django.contrib.gis.db import models as gis_models
from authentication.models import CustomUser


class Zone(models.Model):
    """
    Modèle pour enregistrer les zones géographiques spécifiques.
    """
    nom = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    code = models.CharField(max_length=50, unique=True)
    localisation = models.CharField(max_length=255, blank=True, null=True)
    # Champ géospatial pour enregistrer les coordonnées sous forme de polygone
    geometrie = gis_models.PolygonField(blank=True, null=True, help_text="Polygone représentant la zone géographique")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = gis_models.Manager()

    class Meta:
        verbose_name = 'Zone'
        verbose_name_plural = 'Zones'
        ordering = ['nom']

    def __str__(self):
        return f"{self.nom} ({self.code})"


class Poste(models.Model):
    """
    Modèle pour enregistrer les postes.
    """
    nom = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    zone = models.ForeignKey(Zone, on_delete=models.CASCADE, related_name='postes')
    adresse = models.CharField(max_length=255, blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    responsable = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='postes')
    # Champ géospatial pour enregistrer la position sous forme de point
    position = gis_models.PointField(blank=True, null=True, help_text="Position géographique du poste (latitude, longitude)")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = gis_models.Manager()

    class Meta:
        verbose_name = 'Poste'
        verbose_name_plural = 'Postes'
        ordering = ['nom']
        unique_together = ['nom', 'zone']

    def __str__(self):
        return f"{self.nom} - {self.zone.nom}"


class AgentTerain(models.Model):
    """
    Modèle pour enregistrer les agents.
    """
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    poste = models.ForeignKey(Poste, on_delete=models.CASCADE, related_name='agents')
    is_active = models.BooleanField(default=True)
    ID_agent = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = gis_models.Manager()

    class Meta:
        verbose_name = 'Agent de Terain'
        verbose_name_plural = 'Agents de Terain'
        ordering = ['user']
        unique_together = ['user', 'poste']

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} - {self.poste.nom}"


class Recette(models.Model):
    """
    Modèle pour enregistrer toutes les recettes.
    """

    TYPE_RECETTE_CHOICES = [
        ('peage', 'Péage'),
        ('taxe_routiere', 'Taxe routière'),
        ('amende', 'Amende'),
        ('autre', 'Autre'),
    ]


    TYPE_ENGIN_CHOICES = [
        ('vehicule', 'Véhicule'),
        ('moto', 'Moto')
    ]

    CATEGORIE_ENGIN_CHOICES = [
        ('leger', 'Léger (< 3.5 tonnes)'),
        ('moyen', 'Moyen (3.5 à 7.5 tonnes)'),
        ('lourd', 'Lourd (> 7.5 tonnes)'),
        ('transport', 'Transport en commun'),
    ]

    USAGE_ENGIN_CHOICES = [
        ('transport', 'Transport'),
        ('commercial', 'Commercial'),
        ('agricole', 'Agricole'),
        ('personnel', 'Personnel'),
        ('professionnel', 'Professionnel'),
        ('location', 'Location'),
    ]

    numero = models.CharField(max_length=50, unique=True, blank=True)
    poste = models.ForeignKey(Poste, on_delete=models.CASCADE, related_name='recettes')
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    immatriculation = models.CharField(max_length=20, blank=True, null=True)
    agent = models.ForeignKey(AgentTerain, on_delete=models.SET_NULL, null=True, blank=True, related_name='recettes_creees')
    type_recette = models.CharField(max_length=20, choices=TYPE_RECETTE_CHOICES, default='peage')
    type_engin = models.CharField(max_length=20, choices=TYPE_ENGIN_CHOICES)
    categorie_engin = models.CharField(max_length=20, choices=CATEGORIE_ENGIN_CHOICES, default='leger')
    usage_engin = models.CharField(max_length=20, choices=USAGE_ENGIN_CHOICES)
    poids_engin = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Recette'
        verbose_name_plural = 'Recettes'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['numero']),
            models.Index(fields=['poste', 'created_at']),
        ]

    def save(self, *args, **kwargs):
        """Générer automatiquement le numéro de recette avant la sauvegarde."""
        if not self.numero:
            # Générer un numéro unique basé sur l'année, le mois et un compteur
            from datetime import datetime
            now = datetime.now()
            prefix = f"REC-{now.year}{now.month:02d}"
            
            # Trouver le dernier numéro avec ce préfixe
            last_recette = Recette.objects.filter(
                numero__startswith=prefix
            ).order_by('-numero').first()
            
            if last_recette:
                # Extraire le compteur du dernier numéro
                try:
                    last_counter = int(last_recette.numero.split('-')[-1])
                    counter = last_counter + 1
                except (ValueError, IndexError):
                    counter = 1
            else:
                counter = 1
            
            self.numero = f"{prefix}-{counter:06d}"
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Recette {self.numero} - {self.montant}$"

    
    def already_checked_at_poste(self, poste):
        return CheckingReceipt.objects.filter(recette=self, poste=poste).exists()



class CheckingReceipt(models.Model):
    """
    Modèle pour enregistrer les vérifications des reçus.
    """
    recette = models.ForeignKey(Recette, on_delete=models.CASCADE, related_name='checkings')
    agent = models.ForeignKey(AgentTerain, on_delete=models.SET_NULL, null=True, blank=True, related_name='checkings')
    poste = models.ForeignKey(Poste, on_delete=models.SET_NULL, null=True, blank=True, related_name='checkings')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Checking Receipt'
        verbose_name_plural = 'Checking Receipts'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['recette', 'created_at']),
        ]

    def __str__(self):
        return f"Checking {self.id} - {self.recette.numero}"



class Fraude(models.Model):
    """
    Modèle pour enregistrer les fraudes détectées.
    """
    SEVERITE_CHOICES = [
        ('basse', 'Basse'),
        ('moyenne', 'Moyenne'),
        ('haute', 'Haute'),
        ('critique', 'Critique'),
    ]

    STATUT_CHOICES = [
        ('detectee', 'Détectée'),
        ('en_investigation', 'En investigation'),
        ('confirmee', 'Confirmée'),
        ('rejetee', 'Rejetée'),
        ('resolue', 'Résolue'),
    ]


    TYPE_FRAUDE_CHOICES = [
        ('faux_recu', 'Faux reçu'),
        ('corruption', 'Corruption'),
        ('vehicule_suspect', 'Véhicule suspect'),
        ('autre', 'Autre'),
    ]

    type_fraude = models.CharField(max_length=20, choices=TYPE_FRAUDE_CHOICES)
    localisation = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField()
    severite = models.CharField(max_length=20, choices=SEVERITE_CHOICES, null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='detectee')
    detecteur = models.ForeignKey(AgentTerain, on_delete=models.SET_NULL, null=True, blank=True, related_name='fraudes_detectees')
    contact = models.CharField(max_length=255, blank=True, null=True)
    investigateur = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='fraudes_investigues')
    date_resolution = models.DateTimeField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Signalement de fraude'
        verbose_name_plural = 'Signalements de fraudes'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['type_fraude']),
            models.Index(fields=['severite']),
        ]

    def __str__(self):
        return f"Fraude {self.id} - {self.get_severite_display()} ({self.get_statut_display()})"
