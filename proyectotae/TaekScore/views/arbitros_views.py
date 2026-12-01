from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from ..models import Arbitro
from .decorators import admin_required


# =========================================================
# MÓDULO ÁRBITROS
# =========================================================
@admin_required
def arbitros(request):
    lista_arbitros = Arbitro.objects.all()
    return render(request, "arbitros.html", {"arbitros": lista_arbitros})


@admin_required
def registrar_arbitro(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        ap_paterno = request.POST.get("apellido_paterno")
        ap_materno = request.POST.get("apellido_materno")
        telefono = request.POST.get("telefono")
        correo = request.POST.get("correo")

        if not nombre or not ap_paterno:
            messages.error(request, "El nombre y el apellido paterno son obligatorios.")
            return render(request, "registrar_arbitro.html")

        Arbitro.objects.create(
            nombre=nombre,
            apellido_paterno=ap_paterno,
            apellido_materno=ap_materno or None,
            telefono=telefono or None,
            correo=correo or None,
        )
        messages.success(
            request, f"Árbitro '{nombre} {ap_paterno}' registrado correctamente."
        )
        return redirect("arbitros")
    return render(request, "registrar_arbitro.html")


@admin_required
def editar_arbitro(request, arbitro_id):
    arbitro = get_object_or_404(Arbitro, id=arbitro_id)
    if request.method == "POST":
        arbitro.nombre = request.POST.get("nombre")
        arbitro.apellido_paterno = request.POST.get("apellido_paterno")
        arbitro.apellido_materno = request.POST.get("apellido_materno")
        arbitro.telefono = request.POST.get("telefono")
        arbitro.correo = request.POST.get("correo")
        arbitro.save()
        messages.success(
            request, f"Árbitro '{arbitro.nombre}' actualizado correctamente."
        )
        return redirect("arbitros")
    return render(request, "editar_arbitro.html", {"arbitro": arbitro})


@admin_required
def eliminar_arbitro(request, arbitro_id):
    arbitro = get_object_or_404(Arbitro, id=arbitro_id)
    if request.method == "POST":
        arbitro.delete()
        messages.success(request, "Árbitro eliminado del sistema.")
        return redirect("arbitros")
    return render(request, "confirmar_eliminar_arbitro.html", {"arbitro": arbitro})
