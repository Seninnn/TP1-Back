from django.db import models
from apps.cantante.models import Cantante

class Cancion(models.Model):
    titulo = models.CharField(max_length=100)
    duracion = models.DecimalField(max_digits=4, decimal_places=2)
    cantante = models.ForeignKey(Cantante, on_delete=models.CASCADE, related_name="canciones")

    def __str__(self):
        return f"{self.titulo} - {self.cantante.nombre}"
