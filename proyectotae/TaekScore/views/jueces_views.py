from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from ..models import Juez
from .decorators import admin_required

# =========================================================
# MÓDULO JUECES
# =========================================================


@admin_required
def jueces(request):
    lista = Juez.objects.all()
    return render(request, "jueces.html", {"jueces": lista})


@admin_required
def registrar_juez(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        ap_paterno = request.POST.get("apellido_paterno")
        ap_materno = request.POST.get("apellido_materno")
        telefono = request.POST.get("telefono")
        correo = request.POST.get("correo")

        if not nombre or not ap_paterno:
            messages.error(request, "El nombre y el apellido paterno son obligatorios.")
            return render(request, "registrar_juez.html")

        Juez.objects.create(
            nombre=nombre,
            apellido_paterno=ap_paterno,
            apellido_materno=ap_materno or None,
            telefono=telefono or None,
            correo=correo or None,
        )
        messages.success(
            request, f"Juez '{nombre} {ap_paterno}' registrado correctamente."
        )
        return redirect("jueces")
    return render(request, "registrar_juez.html")


@admin_required
def editar_juez(request, juez_id):
    juez = get_object_or_404(Juez, id=juez_id)
    if request.method == "POST":
        juez.nombre = request.POST.get("nombre")
        juez.apellido_paterno = request.POST.get("apellido_paterno")
        juez.apellido_materno = request.POST.get("apellido_materno")
        juez.telefono = request.POST.get("telefono")
        juez.correo = request.POST.get("correo")
        juez.save()
        messages.success(request, f"Juez '{juez.nombre}' actualizado correctamente.")
        return redirect("jueces")
    return render(request, "editar_juez.html", {"juez": juez})


@admin_required
def eliminar_juez(request, juez_id):
    juez = get_object_or_404(Juez, id=juez_id)
    if request.method == "POST":
        juez.delete()
        messages.success(request, "Juez eliminado del sistema.")
        return redirect("jueces")
    return render(request, "confirmar_eliminar_juez.html", {"juez": juez})
