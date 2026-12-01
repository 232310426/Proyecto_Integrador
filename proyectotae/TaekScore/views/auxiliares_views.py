from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .decorators import admin_required

# =========================================================
# NAVEGACIÓN Y DASHBOARD
# =========================================================


def inicio(request):
    return render(request, "inicio.html")


def dashboard(request):
    if "admin_id" not in request.session:
        return redirect("login")
    return render(request, "dashboard.html")


# =========================================================
# VISTAS AUXILIARES / PANEL
# =========================================================
@admin_required
def generar_pdf_panel(request):
    return render(request, "generar_pdf.html")


@admin_required
def perfil_admin(request):
    return render(request, "perfil.html")


@admin_required
def editarPerfil(request):
    return render(request, "editarPerfil.html")


@admin_required
def eliminarPerfil(request):
    return render(request, "eliminarPerfil.html")


@admin_required
def confirmarEliminarPerfil(request):
    return render(request, "confirmarEliminarPerfil.html")


@admin_required
def perfilEliminado(request):
    return render(request, "perfilEliminado.html")


@admin_required
def lista_usuarios(request):
    return render(request, "listaUsuarios.html")


@admin_required
def puntuaciones(request):
    return render(request, "puntuaciones.html")


@admin_required
def ajustes(request):
    return render(request, "ajustes.html")


@admin_required
def soporte(request):
    return render(request, "soporte.html")
