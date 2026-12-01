import random
from datetime import date
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
# from weasyprint import HTML
try:
    from weasyprint import HTML
except ImportError:
    HTML = None
except OSError:
    HTML = None
    
from ..models import Escuela, Peleador, SedeTorneo
from .decorators import admin_required

# =========================================================
# MÓDULO PELEADORES
# =========================================================


@admin_required
def peleadores(request):
    lista = Peleador.objects.all()
    return render(request, "peleadores.html", {"peleadores": lista})


@admin_required
def registrar_peleador(request):
    escuelas = Escuela.objects.all()
    if request.method == "POST":
        Peleador.objects.create(
            nombre=request.POST.get("nombre"),
            apellido_paterno=request.POST.get("apellido_paterno"),
            apellido_materno=request.POST.get("apellido_materno"),
            fecha_nacimiento=request.POST.get("fecha_nacimiento") or None,
            sexo=request.POST.get("sexo"),
            peso=request.POST.get("peso"),
            cinta=request.POST.get("cinta"),
            escuela_id=request.POST.get(
                "escuela"
            ),  # Asegúrate que coincida con tu modelo
        )
        messages.success(request, "Peleador registrado.")
        return redirect("peleadores")
    return render(request, "registrar_peleador.html", {"escuelas": escuelas})


@admin_required
def editar_peleador(request, peleador_id):
    peleador = get_object_or_404(Peleador, id=peleador_id)
    escuelas = Escuela.objects.all()
    if request.method == "POST":
        peleador.nombre = request.POST.get("nombre")
        peleador.apellido_paterno = request.POST.get("apellido_paterno")
        peleador.apellido_materno = request.POST.get("apellido_materno")
        peleador.fecha_nacimiento = request.POST.get("fecha_nacimiento") or None
        peleador.sexo = request.POST.get("sexo")
        peleador.peso = request.POST.get("peso")
        peleador.cinta = request.POST.get("cinta")
        peleador.escuela_id = request.POST.get("escuela")
        peleador.save()
        messages.success(request, "Datos actualizados correctamente.")
        return redirect("peleadores")
    return render(
        request, "editar_peleador.html", {"peleador": peleador, "escuelas": escuelas}
    )


@admin_required
def eliminar_peleador(request, peleador_id):
    peleador = get_object_or_404(Peleador, id=peleador_id)
    if request.method == "POST":
        peleador.delete()
        messages.success(request, "Peleador eliminado del sistema.")
        return redirect("peleadores")
    return render(request, "confirmar_eliminar.html", {"peleador": peleador})


# =========================================================
# MÓDULO PDF MAESTRO (UNIVERSIDAD)
# =========================================================

def obtener_categoria_peso(peso_float, sexo):
    limites_varonil = [
        (54.0, "54"), (58.0, "58"), (63.0, "63"), (68.0, "68"),
        (74.0, "74"), (80.0, "80"), (87.0, "87"), (999.0, "+87"),
    ]
    limites_femenil = [
        (46.0, "46"), (49.0, "49"), (53.0, "53"), (57.0, "57"),
        (62.0, "62"), (67.0, "67"), (73.0, "73"), (999.0, "+73"),
    ]
    tabla = limites_varonil if sexo.lower().startswith("m") else limites_femenil
    for limite, nombre in tabla:
        if peso_float <= limite:
            return nombre
    return tabla[-1][1]

@admin_required
def generar_pdf(request, cintas, sexo):
   
    sede_obj = SedeTorneo.objects.filter(es_sede_activa=True).first()
    
    nombre_sede = sede_obj.nombre if sede_obj else "Sede No Registrada"
    
    fecha_torneo = sede_obj.fecha_evento.strftime("%d/%m/%Y") if (sede_obj and sede_obj.fecha_evento) else "Fecha por definir"

    diccionario_cintas = {
        "blancas-amarillas": ["Blanca", "Amarilla"],
        "verdes-azules": ["Verde", "Azul"],
        "rojas-negras": ["Roja", "Negra"],
    }
    cintas_buscar = diccionario_cintas.get(cintas, ["Verde", "Azul"])

    peleadores_todos = Peleador.objects.filter(
        cinta__in=cintas_buscar, sexo__iregex=r"^" + ("f" if sexo == "femenil" else "m")
    )

    categorias = {}
    for p in peleadores_todos:
        cat = obtener_categoria_peso(float(p.peso), p.sexo)
        if cat not in categorias:
            categorias[cat] = []
        categorias[cat].append(p)

    graficas_finales = []
    pesos_ordenados = (
        ["54", "58", "63", "68", "74", "80", "87", "+87"]
        if sexo == "varonil"
        else ["46", "49", "53", "57", "62", "67", "73", "+73"]
    )

    for peso_oficial in pesos_ordenados:
        lista_peleadores = categorias.get(peso_oficial, [])
        if not lista_peleadores:
            graficas_finales.append({
                "categoria": f"{cintas.replace('-', ' y ').upper()} {sexo.upper()}",
                "peso_especifico": f"UNIVERSIDAD {peso_oficial} KGS",
                "vacio": True,
            })
            continue

        random.shuffle(lista_peleadores)
        for i in range(0, len(lista_peleadores), 4):
            bloque = lista_peleadores[i : i + 4]
            while len(bloque) < 4:
                bloque.append(None)
            graficas_finales.append({
                "categoria": f"{cintas.replace('-', ' y ').upper()} {sexo.upper()}",
                "peso_especifico": f"UNIVERSIDAD {peso_oficial} KGS",
                "p1": bloque[0], "color_p1": "azul" if bloque[0] else "bye",
                "p2": bloque[1], "color_p2": "rojo" if bloque[1] else "bye",
                "p3": bloque[2], "color_p3": "azul" if bloque[2] else "bye",
                "p4": bloque[3], "color_p4": "rojo" if bloque[3] else "bye",
                "vacio": False,
            })

   
    context = {
        "graficas": graficas_finales,
        "nombre_sede": nombre_sede,
        "fecha": fecha_torneo
    }

    html_string = render_to_string("plantilla_bracket_pdf.html", context)
    
    nombre_archivo = f"Graficas_{cintas}_{sexo}.pdf"
    
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{nombre_archivo}"'
    
    HTML(string=html_string, base_url=request.build_absolute_uri("/")).write_pdf(response)
    return response

# =========================================================
# VISTAS DE ESTADÍSTICAS Y PELEADORES
# =========================================================

@admin_required
def estadisticas_generales(request):
    peleadores = Peleador.objects.select_related('escuela').all()
    total_peleadores = peleadores.count()
    
    contexto = {
        'total_peleadores': total_peleadores,
        'peleadores': peleadores,
    }
    return render(request, "estadisticas.html", contexto)

@admin_required
def listar_peleadores(request):
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("SELECT count(*) FROM taekscore_peleador")
        row = cursor.fetchone()
        print(f"DEBUG: Cantidad de registros en la tabla real: {row[0]}")
    
    lista = Peleador.objects.all()
    return render(request, "estadisticas.html", {"peleadores": lista})

@admin_required
def estadisticas_peleador_pdf(request, peleador_id):
  
    peleador = get_object_or_404(Peleador, id=peleador_id)
    
    
    html_string = render_to_string("ficha_peleador_pdf.html", {"p": peleador})
    
   
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="Ficha_{peleador.nombre}.pdf"'
    

    HTML(string=html_string, base_url=request.build_absolute_uri("/")).write_pdf(response)
    
    return response