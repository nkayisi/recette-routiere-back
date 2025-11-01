from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
import logging

logger = logging.getLogger('authentication')


class AuthenticationMiddleware(MiddlewareMixin):
    """
    Middleware personnalisé pour la gestion de l'authentification.
    """

    def process_request(self, request):
        """
        Traite les requêtes entrantes.
        """
        # Enregistrer les requêtes d'authentification
        if request.path.startswith('/api/auth/'):
            logger.info(f"Requête d'authentification: {request.method} {request.path}")
        return None

    def process_response(self, request, response):
        """
        Traite les réponses sortantes.
        """
        # Enregistrer les réponses d'authentification
        if request.path.startswith('/api/auth/'):
            logger.info(f"Réponse d'authentification: {response.status_code}")
        return response


class ErrorHandlingMiddleware(MiddlewareMixin):
    """
    Middleware pour la gestion centralisée des erreurs.
    """

    def process_exception(self, request, exception):
        """
        Traite les exceptions non gérées.
        """
        logger.error(f"Exception non gérée: {str(exception)}", exc_info=True)
        return JsonResponse({
            'success': False,
            'message': 'Une erreur serveur s\'est produite.',
            'error': str(exception) if request.user.is_staff else 'Erreur interne'
        }, status=500)
