import os
import random
from datetime import datetime, timedelta

import django
from django.utils import timezone

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "configtkd.settings")
django.setup()

from TaekScore.models import (
    Arbitro,
    Combate,
    Escuela,
    Juez,
    Peleador,
    Puntuacion,
    Resultado,
    ValoracionPuntuacion,
)


def completar_torneo_con_rivales():
    print("🥋 [PROCESANDO] Leyendo datos reales y generando entorno de competencia...")

    # Nombres y apellidos realistas de la Comarca Lagunera para los rivales
    NOMBRES_M = [
        "Carlos",
        "Alejandro",
        "Diego",
        "Luis",
        "Kevin",
        "Omar",
        "Edgardo",
        "Uriel",
        "Javier",
        "Josué",
    ]
    APELLIDOS_LAGUNA = [
        "Fraire",
        "Antúnez",
        "Sifuentes",
        "Vitela",
        "Cazares",
        "Villarreal",
        "García",
        "López",
        "Hernández",
        "Flores",
        "Mesta",
        "Arias",
        "Pérez",
        "Luna",
    ]

    # 1. PUNTUACIONES
    if not ValoracionPuntuacion.objects.exists():
        p_puno = ValoracionPuntuacion.objects.create(tecnica="Puño", puntos=1)
        p_peto = ValoracionPuntuacion.objects.create(tecnica="Patada al Peto", puntos=2)
        p_casco = ValoracionPuntuacion.objects.create(
            tecnica="Patada al Casco", puntos=3
        )
        p_g_peto = ValoracionPuntuacion.objects.create(
            tecnica="Patada con Giro al Peto", puntos=4
        )
        p_g_casco = ValoracionPuntuacion.objects.create(
            tecnica="Patada con Giro al Casco", puntos=5
        )
    else:
        p_puno = ValoracionPuntuacion.objects.filter(tecnica="Puño").first()
        p_peto = ValoracionPuntuacion.objects.filter(tecnica="Patada al Peto").first()
        p_casco = ValoracionPuntuacion.objects.filter(tecnica="Patada al Casco").first()
        p_g_peto = ValoracionPuntuacion.objects.filter(
            tecnica="Patada con Giro al Peto"
        ).first()
        p_g_casco = ValoracionPuntuacion.objects.filter(
            tecnica="Patada con Giro al Casco"
        ).first()

    tecnicas_pool = [p_puno, p_peto, p_casco, p_g_peto, p_g_casco]

    # Limpiamos solo tablas de competencia por si acaso, para no duplicar combates obsoletos
    Combate.objects.all().delete()
    Puntuacion.objects.all().delete()
    Resultado.objects.all().delete()

    # 2. ESCUELAS EXTRA (Evitamos duplicar el Tec de Lerdo si ya lo cargaste)
    unis_rivales = [
        {
            "nombre": "Instituto Tecnológico de la Laguna",
            "mun": "Torreón",
            "est": "Coahuila",
            "tel": "8717051313",
        },
        {
            "nombre": "Universidad Juárez del Estado de Durango (UJED)",
            "mun": "Gómez Palacio",
            "est": "Durango",
            "tel": "8717144005",
        },
        {
            "nombre": "Universidad Autónoma de la Laguna (UAL)",
            "mun": "Torreón",
            "est": "Coahuila",
            "tel": "8717290100",
        },
    ]

    escuelas_competidoras = list(Escuela.objects.all())  # Ya incluye a Lerdo
    for u in unis_rivales:
        esc, created = Escuela.objects.get_or_create(
            nombre_escuela=u["nombre"],
            defaults={
                "municipio": u["mun"],
                "estado": u["est"],
                "telefono": u["tel"],
                "correo": f"deportes@{u['mun'].lower().replace(' ', '')}.edu.mx",
            },
        )
        if created:
            escuelas_competidoras.append(esc)

    # 3. EXTRAER PELEADORES CINTA NEGRA REALES (Los del Tec de Lerdo que cargaste con el JSON)
    # Buscaremos a tus compañeros varones Cinta Negra para armar los tiros
    pool_competidores = list(Peleador.objects.filter(cinta="Negra", sexo="M"))
    print(
        f"✅ Detectados {len(pool_competidores)} competidores reales tuyos del Tec de Lerdo para la categoría Negra."
    )

    # Generamos rivales de las otras escuelas para que tengan contra quién pelear (Cinta Negra, Masculino, ~73kg)
    for esc in escuelas_competidoras:
        if esc.nombre_escuela == "Tec de Lerdo":
            continue  # Saltamos tu escuela, ya tiene sus alumnos arriba

        for _ in range(2):  # 2 rivales por cada universidad externa
            pelea = Peleador.objects.create(
                nombre=random.choice(NOMBRES_M),
                apellido_paterno=random.choice(APELLIDOS_LAGUNA),
                apellido_materno=random.choice(APELLIDOS_LAGUNA),
                fecha_nacimiento=datetime.strptime("2004-02-20", "%Y-%m-%d").date(),
                sexo="M",
                peso=round(random.uniform(70.0, 75.0), 2),
                cinta="Negra",
                escuela=esc,
            )
            pool_competidores.append(pelea)

    # 4. JUECES Y ÁRBITROS
    Juez.objects.all().delete()
    Arbitro.objects.all().delete()
    jueces_lista = [
        Juez.objects.create(
            nombre=random.choice(NOMBRES_M),
            apellido_paterno=random.choice(APELLIDOS_LAGUNA),
            apellido_materno=random.choice(APELLIDOS_LAGUNA),
            telefono=f"871700000{i}",
            correo=f"juez{i}@taescore.com",
        )
        for i in range(1, 5)
    ]
    arbitros_lista = [
        Arbitro.objects.create(
            nombre=random.choice(NOMBRES_M),
            apellido_paterno=random.choice(APELLIDOS_LAGUNA),
            apellido_materno=random.choice(APELLIDOS_LAGUNA),
            telefono=f"871800000{i}",
            correo=f"referi{i}@taescore.com",
        )
        for i in range(1, 3)
    ]

    # 5. SIMULAR COMBATES EMBARRANDO A TUS COMPAÑEROS REALES
    random.shuffle(pool_competidores)
    print("🥊 Cruzando llaves y simulando ráfagas de puntos por round...")

    # Armamos combates emparejando de 2 en 2
    for idx in range(0, len(pool_competidores) - 1, 2):
        p_azul = pool_competidores[idx]
        p_rojo = pool_competidores[idx + 1]

        combate = Combate.objects.create(
            fecha=timezone.now() - timedelta(hours=random.randint(1, 3)),
            peleador_azul=p_azul,
            peleador_rojo=p_rojo,
            arbitro_central=random.choice(arbitros_lista),
            estado_combate="FINALIZADO",
            duracion_total_segundos=360,
            fase_torneo="Cuartos de Final",
            numero_grafica=101,
        )

        puntos_azul, puntos_rojo = 0, 0
        for round_num in range(1, 4):
            for _ in range(random.randint(4, 7)):
                segundo = random.randint(5, 115)
                tecnica_usada = random.choice(tecnicas_pool)
                receptor = random.choice([p_azul, p_rojo])

                if receptor == p_azul:
                    puntos_azul += tecnica_usada.puntos
                else:
                    puntos_rojo += tecnica_usada.puntos

                Puntuacion.objects.create(
                    combate=combate,
                    peleador=receptor,
                    juez=random.choice(jueces_lista),
                    valoracion=tecnica_usada,
                    es_penalizacion=False,
                    num_round=round_num,
                    segundo_exacto=segundo,
                    ts=timezone.now(),
                )

        ganador = p_azul if puntos_azul > puntos_rojo else p_rojo
        Resultado.objects.create(
            combate=combate,
            ganador=ganador,
            metodo_victoria="Por Puntos (PTF)",
            observaciones=f"Pelea oficial del Torneo Universitario. Marcador final: {max(puntos_azul, puntos_rojo)} - {min(puntos_azul, puntos_rojo)}.",
        )

    print("\n=========================================================")
    print("🚀 ¡SISTEMA COMBINADO CON ÉXITO!")
    print(f"🥋 Tus compañeros del Tec Lerdo se respetaron al 100%.")
    print(f"🥊 Combates totales armados para las llaves: {Combate.objects.count()}")
    print("=========================================================")


if __name__ == "__main__":
    completar_torneo_con_rivales()
