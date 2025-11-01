from django.core.management.base import BaseCommand
from authentication.models import CustomUser


class Command(BaseCommand):
    help = 'Crée des utilisateurs de test pour le développement'

    def add_arguments(self, parser):
        parser.add_argument(
            '--count',
            type=int,
            default=5,
            help='Nombre d\'utilisateurs à créer (défaut: 5)'
        )

    def handle(self, *args, **options):
        count = options['count']

        for i in range(count):
            email = f'testuser{i}@example.com'
            phone_number = f'+3361234567{i}'

            # Vérifier si l'utilisateur existe déjà
            if CustomUser.objects.filter(email=email).exists():
                self.stdout.write(self.style.WARNING(f'Utilisateur {email} existe déjà'))
                continue

            user = CustomUser.objects.create_user(
                email=email,
                phone_number=phone_number,
                password='TestPassword123',
                first_name=f'Test{i}',
                last_name=f'User{i}',
                is_email_verified=True,
                is_phone_verified=True
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f'Utilisateur créé: {user.email} ({user.phone_number})'
                )
            )

        self.stdout.write(
            self.style.SUCCESS(f'{count} utilisateurs de test ont été créés')
        )
