from rest_framework.response import Response
from rest_framework import status


class SuccessResponse(Response):
    """
    Réponse de succès personnalisée.
    """
    def __init__(self, message=None, data=None, status_code=status.HTTP_200_OK, **kwargs):
        response_data = {
            'success': True,
            'message': message or 'Opération réussie',
        }
        if data:
            response_data['data'] = data
        response_data.update(kwargs)
        super().__init__(response_data, status=status_code)


class ErrorResponse(Response):
    """
    Réponse d'erreur personnalisée.
    """
    def __init__(self, message=None, errors=None, status_code=status.HTTP_400_BAD_REQUEST, **kwargs):
        response_data = {
            'success': False,
            'message': message or 'Une erreur s\'est produite',
        }
        if errors:
            response_data['errors'] = errors
        response_data.update(kwargs)
        super().__init__(response_data, status=status_code)


class PaginatedResponse(Response):
    """
    Réponse paginée personnalisée.
    """
    def __init__(self, data=None, count=None, next_url=None, previous_url=None, page_size=None, **kwargs):
        response_data = {
            'success': True,
            'count': count,
            'next': next_url,
            'previous': previous_url,
            'page_size': page_size,
            'results': data,
        }
        response_data.update(kwargs)
        super().__init__(response_data, status=status.HTTP_200_OK)
