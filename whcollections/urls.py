from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GameViewSet, FactionViewSet, MiniatureViewSet, CollectionViewSet

router = DefaultRouter()
router.register(r'games', GameViewSet)
router.register(r'factions', FactionViewSet)
router.register(r'miniatures', MiniatureViewSet)
router.register(r'collections', CollectionViewSet, basename='collection')


urlpatterns = [
    path('', include(router.urls)),
]
