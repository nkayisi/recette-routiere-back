from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework.fields import SerializerMethodField
from .models import CustomUser
from recette_routiere.models import AgentTerain


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer pour l'enregistrement d'un nouvel utilisateur.
    """
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = CustomUser
        fields = ['email', 'phone_number', 'first_name', 'last_name', 'password', 'password_confirm']

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({"password": "Les mots de passe ne correspondent pas."})
        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = CustomUser.objects.create_user(**validated_data, password=password)
        return user


class UserLoginSerializer(serializers.Serializer):
    """
    Serializer pour la connexion par email/téléphone et mot de passe.
    """
    login = serializers.CharField(help_text="Email ou numéro de téléphone")
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        login = data.get('login')
        password = data.get('password')

        if not login or not password:
            raise serializers.ValidationError("Email/Téléphone et mot de passe sont requis.")

        # Essayer de trouver l'utilisateur par email ou téléphone
        user = None
        if '@' in login:
            # C'est un email
            try:
                user = CustomUser.objects.get(email=login)
            except CustomUser.DoesNotExist:
                raise serializers.ValidationError("Email ou mot de passe incorrect.")
        else:
            # C'est un numéro de téléphone
            try:
                user = CustomUser.objects.get(phone_number=login)
            except CustomUser.DoesNotExist:
                raise serializers.ValidationError("Numéro de téléphone ou mot de passe incorrect.")

        # Vérifier le mot de passe
        if not user.check_password(password):
            raise serializers.ValidationError("Email/Téléphone ou mot de passe incorrect.")

        if not user.is_active:
            raise serializers.ValidationError("Cet utilisateur est désactivé.")

        data['user'] = user
        return data


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer pour afficher les informations de l'utilisateur.
    """
    agent_id = serializers.SerializerMethodField()
    nom_poste = serializers.SerializerMethodField()

    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'phone_number', 'first_name', 'last_name', 'is_email_verified', 'is_phone_verified', 'agent_id', 'nom_poste', 'created_at']
        read_only_fields = ['id', 'created_at']

    def get_agent_id(self, obj):
        agent = AgentTerain.objects.get(user=obj)
        return agent.id if agent else None

    def get_nom_poste(self, obj):
        agent = AgentTerain.objects.get(user=obj)
        return agent.poste.nom if agent else None

class ChangePasswordSerializer(serializers.Serializer):
    """
    Serializer pour changer le mot de passe.
    """
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, min_length=8)
    new_password_confirm = serializers.CharField(write_only=True, min_length=8)

    def validate(self, data):
        if data['new_password'] != data['new_password_confirm']:
            raise serializers.ValidationError({"new_password": "Les mots de passe ne correspondent pas."})
        return data
