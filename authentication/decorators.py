from functools import wraps
from rest_framework.response import Response
from rest_framework import status
from django.core.cache import cache
from .logging_config import logger


def rate_limit(max_requests=5, timeout=300):
    """
    Décorateur pour limiter le nombre de requêtes par utilisateur.
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            # Utiliser l'IP de l'utilisateur ou l'ID de l'utilisateur
            key = f"rate_limit_{request.user.id or request.META.get('REMOTE_ADDR')}"
            request_count = cache.get(key, 0)

            if request_count >= max_requests:
                logger.warning(f"Rate limit exceeded for {key}")
                return Response(
                    {'error': 'Trop de requêtes. Veuillez réessayer plus tard.'},
                    status=status.HTTP_429_TOO_MANY_REQUESTS
                )

            cache.set(key, request_count + 1, timeout)
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def log_action(action_name):
    """
    Décorateur pour enregistrer les actions importantes.
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            user = request.user.email if request.user.is_authenticated else 'Anonymous'
            logger.info(f"Action: {action_name} by {user}")
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def require_email_verified(view_func):
    """
    Décorateur pour vérifier que l'email est vérifié.
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentification requise.'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        if not request.user.is_email_verified:
            return Response(
                {'error': 'Votre email doit être vérifié.'},
                status=status.HTTP_403_FORBIDDEN
            )
        return view_func(request, *args, **kwargs)
    return wrapper


def require_phone_verified(view_func):
    """
    Décorateur pour vérifier que le téléphone est vérifié.
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentification requise.'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        if not request.user.is_phone_verified:
            return Response(
                {'error': 'Votre numéro de téléphone doit être vérifié.'},
                status=status.HTTP_403_FORBIDDEN
            )
        return view_func(request, *args, **kwargs)
    return wrapper
