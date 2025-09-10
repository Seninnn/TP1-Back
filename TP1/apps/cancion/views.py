from django.shortcuts import render
from .models import Cancion

def lista_canciones(request):
    canciones = Cancion.objects.all()
    return render(request, "cancion/lista_canciones.html", {"canciones": canciones})
