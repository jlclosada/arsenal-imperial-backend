from rest_framework import serializers
from .models import Collection, Faction, Miniature, Game

class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Game
        fields = ['id', 'name', 'description', 'factions']  # si quieres listar las facciones

class FactionSerializer(serializers.ModelSerializer):
    game = GameSerializer(many=True, read_only=True)

    class Meta:
        model = Faction
        fields = ['id', 'name', 'description', 'game']

class MiniatureSerializer(serializers.ModelSerializer):
    factions = FactionSerializer(many=True, read_only=True)

    class Meta:
        model = Miniature
        fields = ['id', 'name', 'image_url', 'gw_url', 'factions']

class CollectionSerializer(serializers.ModelSerializer):
    miniatures = MiniatureSerializer(many=True, read_only=True)
    game = GameSerializer(read_only=True)
    factions = FactionSerializer(many=True, read_only=True)
    creator = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Collection
        fields = ['id', 'name', 'creator', 'game', 'factions', 'miniatures', 'created_at']
