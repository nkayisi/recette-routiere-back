from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import CustomUser


@receiver(post_save, sender=CustomUser)
def send_welcome_email(sender, instance, created, **kwargs):
    """
    Envoie un email de bienvenue après la création d'un nouvel utilisateur.
    """
    if created:
        subject = 'Bienvenue sur Recette Routière!'
        message = f"""
        Bonjour {instance.first_name},

        Merci de vous être inscrit sur Recette Routière!

        Votre compte a été créé avec succès.
        Email: {instance.email}
        Téléphone: {instance.phone_number or 'Non fourni'}

        Vous pouvez maintenant vous connecter à votre compte.

        Cordialement,
        L'équipe Recette Routière
        """
        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [instance.email],
                fail_silently=True,
            )
        except Exception as e:
            print(f"Erreur lors de l'envoi de l'email: {e}")


@receiver(post_save, sender=CustomUser)
def log_user_creation(sender, instance, created, **kwargs):
    """
    Enregistre la création d'un nouvel utilisateur dans les logs.
    """
    if created:
        print(f"Nouvel utilisateur créé: {instance.email} ({instance.phone_number})")
