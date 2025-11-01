"""
Tâches Celery pour l'application d'authentification.
À utiliser si Celery est configuré dans le projet.
"""

# from celery import shared_task
# from django.core.mail import send_mail
# from django.conf import settings
# from .models import CustomUser


# @shared_task
# def send_verification_email(user_id):
#     """
#     Envoie un email de vérification à l'utilisateur.
#     """
#     try:
#         user = CustomUser.objects.get(id=user_id)
#         subject = 'Vérifiez votre email'
#         message = f"""
#         Bonjour {user.first_name},

#         Veuillez vérifier votre email en cliquant sur le lien ci-dessous:
#         http://localhost:3000/verify-email/{user.id}/

#         Cordialement,
#         L'équipe Recette Routière
#         """
#         send_mail(
#             subject,
#             message,
#             settings.DEFAULT_FROM_EMAIL,
#             [user.email],
#             fail_silently=False,
#         )
#     except CustomUser.DoesNotExist:
#         pass


# @shared_task
# def send_verification_sms(user_id):
#     """
#     Envoie un SMS de vérification à l'utilisateur.
#     """
#     try:
#         user = CustomUser.objects.get(id=user_id)
#         # Intégrer avec un service SMS (Twilio, etc.)
#         # message = f"Votre code de vérification est: {generate_verification_code()}"
#         # send_sms(user.phone_number, message)
#     except CustomUser.DoesNotExist:
#         pass


# @shared_task
# def cleanup_expired_tokens():
#     """
#     Nettoie les tokens expirés de la base de données.
#     """
#     from rest_framework_simplejwt.models import TokenBlacklist
#     TokenBlacklist.objects.filter(blacklisted_at__lt=timezone.now() - timedelta(days=7)).delete()
