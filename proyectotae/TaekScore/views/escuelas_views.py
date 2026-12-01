from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from ..models import Coach, Escuela, SedeTorneo
from .decorators import admin_required


# =========================================================
# MÓDULO SEDE
# =========================================================
@admin_required
def gestionar_sede(request):
   
    sede_activa = SedeTorneo.objects.filter(es_sede_activa=True).first()

    if request.method == "POST":
       
        SedeTorneo.objects.all().update(es_sede_activa=False)

        # Creamos la nueva
        SedeTorneo.objects.create(
            nombre=request.POST.get("nombre"),
            direccion=request.POST.get("direccion"),
            fecha_evento=request.POST.get("fecha"),
            encargado=request.POST.get("encargado"),
            es_sede_activa=True,
        )
        messages.success(request, "¡Sede del torneo actualizada correctamente!")
        return redirect("gestionar_sede")

    return render(request, "configurar_sede.html", {"sede": sede_activa})


# =========================================================
# MÓDULO ESCUELAS
# =========================================================
@admin_required
def escuelas(request):
    lista = Escuela.objects.all()
    return render(request, "escuelas.html", {"escuelas": lista})


@admin_required
def registrar_escuela(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre_escuela")
        Escuela.objects.create(
            nombre_escuela=nombre,
            municipio=request.POST.get("municipio"),
            estado=request.POST.get("estado"),
            telefono=request.POST.get("telefono") or None,
            correo=request.POST.get("correo") or None,
        )
        messages.success(request, f"Escuela '{nombre}' registrada.")
        return redirect("escuelas")
    return render(request, "registrar_escuela.html")


# =========================================================
# MÓDULO COACHES - VISTA ACTUALIZADA
# =========================================================
@admin_required
def registrar_coach(request, escuela_id):
    escuela = get_object_or_404(Escuela, id=escuela_id)
    roles_existentes = escuela.coaches.values_list("rol", flat=True)

    if request.method == "POST":
        nuevo_rol = request.POST.get("rol")

        if nuevo_rol in roles_existentes:
            messages.error(request, f"Ya existe un coach con el rol {nuevo_rol}.")
            return redirect("registrar_coach", escuela_id=escuela_id)

        Coach.objects.create(
            escuela=escuela,
            nombre=request.POST.get("nombre"),
            apellido_paterno=request.POST.get("apellido_paterno"),
            apellido_materno=request.POST.get(
                "apellido_materno", ""
            ),
            rol=nuevo_rol,
            telefono=request.POST.get("telefono") or None,
        )
        messages.success(request, "Coach registrado exitosamente.")
        return redirect("escuelas")

    return render(
        request,
        "registrar_coach.html",
        {"escuela": escuela, "roles_existentes": roles_existentes},
    )


# =========================================================
# OTRAS FUNCIONES
# =========================================================
@admin_required
def editar_escuela(request, escuela_id):
    escuela = get_object_or_404(Escuela, id=escuela_id)
    if request.method == "POST":
        escuela.nombre_escuela = request.POST.get("nombre_escuela")
        escuela.municipio = request.POST.get("municipio")
        escuela.estado = request.POST.get("estado")
        escuela.save()
        messages.success(request, "Escuela actualizada.")
        return redirect("escuelas")
    return render(request, "editar_escuela.html", {"escuela": escuela})


# =========================================================
# MÓDULO ESCUELAS
# =========================================================


@admin_required
def eliminar_escuela(request, escuela_id):
    escuela = get_object_or_404(Escuela, id=escuela_id)
    if request.method == "POST":
        escuela.delete()
        messages.success(request, "Escuela eliminada correctamente.")
        return redirect("escuelas")
    return render(request, "confirmar_eliminar_escuela.html", {"escuela": escuela})


# =========================================================
# MÓDULO EDITAR/ELIMINAR COACH
# =========================================================
@admin_required
def editar_coach(request, coach_id):
    coach = get_object_or_404(Coach, id=coach_id)

    if request.method == "POST":
        
        nuevo_nombre = request.POST.get("nombre")
        nuevo_apellido = request.POST.get("apellido_paterno")
        nuevo_apellido_materno = request.POST.get(
            "apellido_materno", ""
        )  
        nuevo_telefono = request.POST.get("telefono")
        nuevo_rol = request.POST.get("rol")

        
        if (
            Coach.objects.filter(escuela=coach.escuela, rol=nuevo_rol)
            .exclude(id=coach.id)
            .exists()
        ):
            messages.error(
                request,
                f"¡Error! Ya existe otro coach con el rol {nuevo_rol} en esta escuela.",
            )
        else:
           
            coach.nombre = nuevo_nombre
            coach.apellido_paterno = nuevo_apellido
            coach.apellido_materno = nuevo_apellido_materno  # Asignamos el materno
            coach.telefono = nuevo_telefono
            coach.rol = nuevo_rol

          
            coach.save()

            messages.success(request, "Coach actualizado correctamente.")
            return redirect("escuelas")

    return render(request, "editar_coach.html", {"coach": coach})


@admin_required
def eliminar_coach(request, coach_id):
    coach = get_object_or_404(Coach, id=coach_id)
    coach.delete()
    messages.success(request, "Coach eliminado correctamente.")
    return redirect("escuelas")
