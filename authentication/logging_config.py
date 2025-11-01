import logging

# Configuration des logs pour l'application d'authentification
logger = logging.getLogger('authentication')

# Créer un handler pour les fichiers
file_handler = logging.FileHandler('authentication.log')
file_handler.setLevel(logging.DEBUG)

# Créer un handler pour la console
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Créer un formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Ajouter les handlers au logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)

logger.setLevel(logging.DEBUG)
