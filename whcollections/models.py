from django.db import models
from django.conf import settings



class Game(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Faction(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    game = models.ManyToManyField(Game, related_name='factions')

    def __str__(self):
        return self.name

class Miniature(models.Model):
    name = models.CharField(max_length=255)
    image_url = models.URLField(blank=True, null=True)
    gw_url = models.URLField(blank=True, null=True)  # enlace a la página de Games Workshop
    factions = models.ManyToManyField(Faction, related_name='miniatures')  # puede pertenecer a varias facciones

    def __str__(self):
        return self.name

class Collection(models.Model):
    name = models.CharField(max_length=255)
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="collections")
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='collections')
    factions = models.ManyToManyField(Faction, related_name='collections')  # varias facciones por colección
    miniatures = models.ManyToManyField(Miniature, related_name='collections', blank=True)  # miniaturas asociadas
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.creator.username})"