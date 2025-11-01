from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Zone, Poste, Recette, Fraude, CheckingReceipt, AgentTerain
from .serializers import (
    ZoneSerializer,
    PosteSerializer,
    RecetteSerializer,
    FraudeSerializer,
    CheckingReceiptSerializer,
    AgentTerainSerializer,
)


class ZoneViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les zones géographiques.
    """
    queryset = Zone.objects.all()
    serializer_class = ZoneSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['nom', 'code']
    search_fields = ['nom', 'code', 'description']
    ordering_fields = ['nom', 'created_at']
    ordering = ['-created_at']

    @action(detail=False, methods=['get'])
    def by_code(self, request):
        """Récupérer une zone par son code."""
        code = request.query_params.get('code')
        if not code:
            return Response(
                {'error': 'Le paramètre code est requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            zone = Zone.objects.get(code=code)
            serializer = self.get_serializer(zone)
            return Response(serializer.data)
        except Zone.DoesNotExist:
            return Response(
                {'error': 'Zone non trouvée.'},
                status=status.HTTP_404_NOT_FOUND
            )


class PosteViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les postes.
    """
    queryset = Poste.objects.all()
    serializer_class = PosteSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['zone', 'is_active']
    search_fields = ['nom', 'adresse', 'email']
    ordering_fields = ['nom', 'created_at']
    ordering = ['-created_at']

    @action(detail=False, methods=['get'])
    def by_zone(self, request):
        """Récupérer tous les postes d'une zone."""
        zone_id = request.query_params.get('zone_id')
        if not zone_id:
            return Response(
                {'error': 'Le paramètre zone_id est requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            postes = Poste.objects.filter(zone_id=zone_id)
            serializer = self.get_serializer(postes, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

    @action(detail=True, methods=['get'])
    def recettes(self, request, pk=None):
        """Récupérer toutes les recettes d'un poste."""
        poste = self.get_object()
        recettes = poste.recettes.all()
        serializer = RecetteSerializer(recettes, many=True)
        return Response(serializer.data)


class RecetteViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les recettes.
    """
    queryset = Recette.objects.all()
    serializer_class = RecetteSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['poste', 'type_recette', 'type_engin']
    search_fields = ['numero', 'immatriculation']
    ordering_fields = ['numero', 'montant', 'created_at']
    ordering = ['-created_at']


    def perform_create(self, serializer):
        """Enregistrer l'agent et le poste automatiquement lors de la création."""
        
        # Récupérer l'agent terrain lié à l'utilisateur connecté
        try:
            agent_terrain = AgentTerain.objects.get(user=self.request.user, is_active=True)
            serializer.save(agent=agent_terrain, poste=agent_terrain.poste)
        except AgentTerain.DoesNotExist:
            from rest_framework.exceptions import ValidationError
            raise ValidationError({
                'error': 'Aucun agent terrain actif trouvé pour cet utilisateur.'
            })


    @action(detail=False, methods=['post'], url_path='check')
    def recette_check(self, request):
        """Vérifier une recette."""
        numero_recette = request.data.get('numero')
        if not numero_recette:
            return Response(
                {'error': 'Le champ numero est requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            recette = Recette.objects.get(numero=numero_recette)
            agent_terrain = AgentTerain.objects.get(user=self.request.user, is_active=True)
            serializer = self.get_serializer(recette)
            if recette.already_checked_at_poste(agent_terrain.poste):
                return Response(
                    {'message': 'Ce reçu a deja été vérifié à ce poste.', 'recette': serializer.data},
                    status=status.HTTP_208_ALREADY_REPORTED
                )

            CheckingReceipt.objects.create(
                recette=recette,
                agent=agent_terrain,
                poste=agent_terrain.poste,
            )
                
            return Response(
                {'message': 'Reçu vérifié avec succès.', 'recette': serializer.data},
                status=status.HTTP_200_OK
            )
        except Recette.DoesNotExist:
            return Response(
                {'error': 'Reçu non trouvé.'},
                status=status.HTTP_404_NOT_FOUND
            )


    @action(detail=False, methods=['get'])
    def by_poste(self, request):
        """Récupérer toutes les recettes d'un poste."""
        poste_id = request.query_params.get('poste_id')
        if not poste_id:
            return Response(
                {'error': 'Le paramètre poste_id est requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            recettes = Recette.objects.filter(poste_id=poste_id)
            serializer = self.get_serializer(recettes, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


    @action(detail=True, methods=['get'])
    def checkings(self, request, pk=None):
        """Récupérer toutes les vérifications d'une recette."""
        recette = self.get_object()
        checkings = recette.checkings.all()
        serializer = CheckingReceiptSerializer(checkings, many=True)
        return Response(serializer.data)


    @action(detail=False, methods=['get'])
    def by_date_range(self, request):
        """Récupérer les recettes dans une plage de dates."""
        from datetime import datetime
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')

        if not start_date or not end_date:
            return Response(
                {'error': 'Les paramètres start_date et end_date sont requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            recettes = Recette.objects.filter(
                date_recette__gte=start_date,
                date_recette__lte=end_date
            )
            serializer = self.get_serializer(recettes, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class CheckingReceiptViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les vérifications des recettes.
    """
    queryset = CheckingReceipt.objects.all()
    serializer_class = CheckingReceiptSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['recette', 'poste', 'agent']
    search_fields = ['recette__numero', 'notes']
    ordering_fields = ['date_checking', 'created_at']
    ordering = ['-date_checking', '-created_at']

    def perform_create(self, serializer):
        """Enregistrer l'agent lors de la création."""
        serializer.save(agent=self.request.user)

    @action(detail=False, methods=['get'])
    def by_recette(self, request):
        """Récupérer toutes les vérifications d'une recette."""
        recette_id = request.query_params.get('recette_id')
        if not recette_id:
            return Response(
                {'error': 'Le paramètre recette_id est requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            checkings = CheckingReceipt.objects.filter(recette_id=recette_id)
            serializer = self.get_serializer(checkings, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class FraudeViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les fraudes.
    """
    queryset = Fraude.objects.all()
    serializer_class = FraudeSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['type_fraude', 'severite', 'statut']
    search_fields = ['description', 'type_fraude', 'localisation']
    ordering_fields = ['severite', 'created_at']
    ordering = ['-created_at']

    def perform_create(self, serializer):
        """Enregistrer le détecteur lors de la création."""
        
        # Récupérer l'agent terrain lié à l'utilisateur connecté
        try:
            agent_terrain = AgentTerain.objects.get(user=self.request.user, is_active=True)
            serializer.save(detecteur=agent_terrain)
        except AgentTerain.DoesNotExist:
            from rest_framework.exceptions import ValidationError
            raise ValidationError({
                'error': 'Aucun agent terrain actif trouvé pour cet utilisateur.'
            })

    @action(detail=False, methods=['get'])
    def by_severite(self, request):
        """Récupérer les fraudes par sévérité."""
        severite = request.query_params.get('severite')
        if not severite:
            return Response(
                {'error': 'Le paramètre severite est requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            fraudes = Fraude.objects.filter(severite=severite)
            serializer = self.get_serializer(fraudes, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

    @action(detail=False, methods=['get'])
    def by_statut(self, request):
        """Récupérer les fraudes par statut."""
        statut = request.query_params.get('statut')
        if not statut:
            return Response(
                {'error': 'Le paramètre statut est requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            fraudes = Fraude.objects.filter(statut=statut)
            serializer = self.get_serializer(fraudes, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class AgentTerainViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les agents de terrain.
    """
    queryset = AgentTerain.objects.all()
    serializer_class = AgentTerainSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['poste', 'is_active', 'user']
    search_fields = ['ID_agent', 'user__first_name', 'user__last_name', 'user__email']
    ordering_fields = ['created_at', 'ID_agent']
    ordering = ['-created_at']

    @action(detail=False, methods=['get'])
    def by_poste(self, request):
        """Récupérer tous les agents d'un poste."""
        poste_id = request.query_params.get('poste_id')
        if not poste_id:
            return Response(
                {'error': 'Le paramètre poste_id est requis.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            agents = AgentTerain.objects.filter(poste_id=poste_id)
            serializer = self.get_serializer(agents, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Récupérer l'agent terrain de l'utilisateur connecté."""
        try:
            agent = AgentTerain.objects.get(user=request.user, is_active=True)
            serializer = self.get_serializer(agent)
            return Response(serializer.data)
        except AgentTerain.DoesNotExist:
            return Response(
                {'error': 'Aucun agent terrain actif trouvé pour cet utilisateur.'},
                status=status.HTTP_404_NOT_FOUND
            )


    @action(detail=True, methods=['get'], url_path='recettes')
    def get_recettes_by_agent(self, request, pk):
        """Récupérer toutes les recettes d'un agent avec pagination."""
        agent = self.get_object()
        if not agent:
            return Response(
                {'error': 'Aucun agent trouvé.'},
                status=status.HTTP_404_NOT_FOUND
            )
        try:
            recettes = Recette.objects.filter(agent=agent).order_by('-created_at')
            
            # Paginer les résultats
            page = self.paginate_queryset(recettes)
            if page is not None:
                serializer = RecetteSerializer(page, many=True)
                return self.get_paginated_response(serializer.data)
            
            # Si la pagination n'est pas activée, retourner tous les résultats
            serializer = RecetteSerializer(recettes, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


    
    @action(detail=True, methods=['get'], url_path='verifications')
    def get_vérifications_by_agent(self, request, pk):
        """Récupérer toutes les vérifications d'un agent avec pagination."""
        agent = self.get_object()
        if not agent:
            return Response(
                {'error': 'Aucun agent trouvé.'},
                status=status.HTTP_404_NOT_FOUND
            )
        try:
            checkings = CheckingReceipt.objects.filter(agent=agent).order_by('-created_at')
            
            # Paginer les résultats
            page = self.paginate_queryset(checkings)
            if page is not None:
                serializer = CheckingReceiptSerializer(page, many=True)
                return self.get_paginated_response(serializer.data)
            
            # Si la pagination n'est pas activée, retourner tous les résultats
            serializer = CheckingReceiptSerializer(checkings, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )



    @action(detail=True, methods=['get'], url_path='signalements')
    def get_signalements_by_agent(self, request, pk):
        """Récupérer toutes les signalements d'un agent avec pagination."""
        agent = self.get_object()
        if not agent:
            return Response(
                {'error': 'Aucun agent trouvé.'},
                status=status.HTTP_404_NOT_FOUND
            )
        try:
            fraudes = Fraude.objects.filter(detecteur=agent).order_by('-created_at')
            
            # Paginer les résultats
            page = self.paginate_queryset(fraudes)
            if page is not None:
                serializer = FraudeSerializer(page, many=True)
                return self.get_paginated_response(serializer.data)
            
            # Si la pagination n'est pas activée, retourner tous les résultats
            serializer = FraudeSerializer(fraudes, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
