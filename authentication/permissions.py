from rest_framework.permissions import BasePermission, IsAuthenticated


class IsAuthenticatedUser(IsAuthenticated):
    """
    Permission pour vérifier que l'utilisateur est authentifié.
    """
    message = 'Authentification requise.'


class IsOwnerOrReadOnly(BasePermission):
    """
    Permission pour vérifier que l'utilisateur est propriétaire de l'objet.
    """
    message = 'Vous n\'avez pas la permission d\'accéder à cette ressource.'

    def has_object_permission(self, request, view, obj):
        # Permettre la lecture à tous les utilisateurs authentifiés
        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True

        # Permettre la modification seulement au propriétaire
        return obj.user == request.user


class IsEmailVerified(BasePermission):
    """
    Permission pour vérifier que l'email est vérifié.
    """
    message = 'Votre email doit être vérifié pour accéder à cette ressource.'

    def has_permission(self, request, view):
        return request.user and request.user.is_email_verified


class IsPhoneVerified(BasePermission):
    """
    Permission pour vérifier que le téléphone est vérifié.
    """
    message = 'Votre numéro de téléphone doit être vérifié pour accéder à cette ressource.'

    def has_permission(self, request, view):
        return request.user and request.user.is_phone_verified
