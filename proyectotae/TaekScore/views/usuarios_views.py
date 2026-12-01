from django.shortcuts import render
from .decorators import admin_required
from TaekScore.models import Coach

@admin_required
def lista_usuarios(request):

    coaches = Coach.objects.filter(rol__iexact="PRINCIPAL").select_related("escuela")

    contexto = {
        "coaches": coaches,
    }
    return render(request, "listaUsuarios.html", contexto)
