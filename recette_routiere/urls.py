from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ZoneViewSet,
    PosteViewSet,
    RecetteViewSet,
    CheckingReceiptViewSet,
    FraudeViewSet,
    AgentTerainViewSet,
)

# Créer un routeur et enregistrer les ViewSets
router = DefaultRouter()
router.register(r'zones', ZoneViewSet, basename='zone')
router.register(r'postes', PosteViewSet, basename='poste')
router.register(r'recettes', RecetteViewSet, basename='recette')
router.register(r'checkings', CheckingReceiptViewSet, basename='checking')
router.register(r'fraudes', FraudeViewSet, basename='fraude')
router.register(r'agents', AgentTerainViewSet, basename='agent')

# Les URLs générées par le routeur
urlpatterns = [
    path('', include(router.urls)),
]