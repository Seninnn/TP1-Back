from django.shortcuts import render
from .models import Cantante

def lista_cantantes(request):
    cantantes = Cantante.objects.all()
    return render(request, "cantante/lista_cantantes.html", {"cantantes": cantantes})
