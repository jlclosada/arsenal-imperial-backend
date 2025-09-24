from rest_framework import viewsets, permissions
from .models import Game, Faction, Miniature, Collection
from .serializers import GameSerializer, FactionSerializer, MiniatureSerializer, CollectionSerializer

# CRUD completo para Games
class GameViewSet(viewsets.ModelViewSet):
    queryset = Game.objects.all()
    serializer_class = GameSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# CRUD completo para Factions
class FactionViewSet(viewsets.ModelViewSet):
    queryset = Faction.objects.all()
    serializer_class = FactionSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# CRUD completo para Miniatures
class MiniatureViewSet(viewsets.ModelViewSet):
    queryset = Miniature.objects.all()
    serializer_class = MiniatureSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# CRUD completo para Collections
class CollectionViewSet(viewsets.ModelViewSet):
    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Collection.objects.none()  # evita errores en Swagger
        return self.queryset.filter(creator=self.request.user)

    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)
