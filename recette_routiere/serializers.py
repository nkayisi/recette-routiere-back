from rest_framework import serializers
from .models import Zone, Poste, Recette, Fraude, CheckingReceipt, AgentTerain
from authentication.models import CustomUser


class UserSimpleSerializer(serializers.ModelSerializer):
    """Sérialiseur simplifié pour l'utilisateur."""
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'first_name', 'last_name']


class ZoneSerializer(serializers.ModelSerializer):
    """Sérialiseur pour le modèle Zone."""
    postes_count = serializers.SerializerMethodField()

    class Meta:
        model = Zone
        fields = [
            'id', 'nom', 'code', 'description', 'localisation',
            'geometrie', 'postes_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'postes_count']

    def get_postes_count(self, obj):
        """Retourner le nombre de postes dans la zone."""
        return obj.postes.count()


class PosteSerializer(serializers.ModelSerializer):
    """Sérialiseur pour le modèle Poste."""
    zone = ZoneSerializer(read_only=True)
    responsable = UserSimpleSerializer(read_only=True)
    responsable_id = serializers.IntegerField(write_only=True, required=False)
    recettes_count = serializers.SerializerMethodField()

    class Meta:
        model = Poste
        fields = [
            'id', 'nom', 'description', 'zone',
            'adresse', 'telephone', 'email', 'responsable',
            'responsable_id', 'position', 'is_active',
            'recettes_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'recettes_count']

    def get_recettes_count(self, obj):
        """Retourner le nombre de recettes du poste."""
        return obj.recettes.count()

    def create(self, validated_data):
        """Créer un poste avec le responsable."""
        responsable_id = validated_data.pop('responsable_id', None)
        poste = Poste.objects.create(**validated_data)
        if responsable_id:
            poste.responsable_id = responsable_id
            poste.save()
        return poste

    def update(self, instance, validated_data):
        """Mettre à jour un poste."""
        responsable_id = validated_data.pop('responsable_id', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if responsable_id:
            instance.responsable_id = responsable_id
        instance.save()
        return instance


class AgentTerainSerializer(serializers.ModelSerializer):
    """Sérialiseur pour le modèle AgentTerain."""
    poste = PosteSerializer(read_only=True)
    user_info = UserSimpleSerializer(read_only=True)

    class Meta:
        model = AgentTerain
        fields = [
            'id', 'user', 'user_info', 'poste', 'is_active',
            'ID_agent', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class RecetteSerializer(serializers.ModelSerializer):
    """Sérialiseur pour le modèle Recette."""
    agent = AgentTerainSerializer(read_only=True)
    poste = PosteSerializer(read_only=True)
    checkings_count = serializers.SerializerMethodField()

    class Meta:
        model = Recette
        fields = [
            'id', 'numero', 'poste', 'montant', 'poids_engin',
            'description', 'immatriculation',
            'agent', 'type_recette', 'type_engin',
            'categorie_engin', 'usage_engin', 'checkings_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'numero', 'agent', 'poste', 'created_at', 'updated_at', 'checkings_count']

    def get_checkings_count(self, obj):
        """Retourner le nombre de vérifications de la recette."""
        return obj.checkings.count()


class CheckingReceiptSerializer(serializers.ModelSerializer):
    """Sérialiseur pour le modèle CheckingReceipt."""
    recette = RecetteSerializer(read_only=True)
    agent = AgentTerainSerializer(read_only=True)
    poste = PosteSerializer(read_only=True)

    class Meta:
        model = CheckingReceipt
        fields = [
            'id', 'recette', 'agent',
            'poste',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'agent', 'created_at', 'updated_at']



class FraudeSerializer(serializers.ModelSerializer):
    """Sérialiseur pour le modèle Fraude."""
    detecteur = AgentTerainSerializer(read_only=True)
    investigateur = UserSimpleSerializer(read_only=True)

    class Meta:
        model = Fraude
        fields = [
            'id', 'type_fraude', 'localisation', 'description',
            'severite', 'statut', 'detecteur',
            'contact', 'investigateur',
            'date_resolution', 'notes',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'detecteur', 'created_at', 'updated_at']

    def create(self, validated_data):
        """Créer une fraude."""
        detecteur_id = validated_data.pop('detecteur_id', None)
        investigateur_id = validated_data.pop('investigateur_id', None)
        fraude = Fraude.objects.create(**validated_data)
        if detecteur_id:
            fraude.detecteur_id = detecteur_id
        if investigateur_id:
            fraude.investigateur_id = investigateur_id
        fraude.save()
        return fraude

    def update(self, instance, validated_data):
        """Mettre à jour une fraude."""
        investigateur_id = validated_data.pop('investigateur_id', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if investigateur_id:
            instance.investigateur_id = investigateur_id
        instance.save()
        return instance