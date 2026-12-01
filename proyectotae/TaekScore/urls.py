from django.urls import path

from TaekScore.views import peleadores_views

from . import views

urlpatterns = [
    # =========================================================
    # NAVEGACIÓN Y DASHBOARD
    # =========================================================
    path("", views.inicio, name="inicio"),
    path("dashboard/", views.dashboard, name="dashboard"),
    # =========================================================
    # AUTENTICACIÓN
    # =========================================================
    path("login/", views.login_view, name="login"),
    path("registro/", views.registro, name="registro"),
    path("logout/", views.logout_view, name="logout"),
    path(
        "recuperar-contrasena/", views.recuperarContraseña, name="recuperar_contrasena"
    ),
    # =========================================================
    # PERFIL DE USUARIO Y AJUSTES
    # =========================================================
    path("perfil/", views.perfil_admin, name="perfil"),
    path("perfil/editar/", views.editar_perfil_admin, name="editar_perfil"),
    path("perfil/eliminar/", views.eliminar_cuenta_admin, name="eliminar_perfil"),
    path(
        "perfil/confirmar-eliminar/",
        views.confirmarEliminarPerfil,
        name="confirmar_eliminar_perfil",
    ),
    path("perfil/eliminado/", views.perfilEliminado, name="perfil_eliminado"),
    path("lista_usuarios/", views.lista_usuarios, name="lista_usuarios"),
    # =========================================================
    # MÓDULO PELEADORES
    # =========================================================
    path("peleadores/", views.peleadores, name="peleadores"),
    path("peleadores/nuevo/", views.registrar_peleador, name="registrar_peleador"),
    path(
        "peleadores/<int:peleador_id>/editar/",
        views.editar_peleador,
        name="editar_peleador",
    ),
    path(
        "peleadores/<int:peleador_id>/eliminar/",
        views.eliminar_peleador,
        name="eliminar_peleador",
    ),
    # =========================================================
    # MÓDULO ESCUELAS
    # =========================================================
    path("escuelas/", views.escuelas, name="escuelas"),
    path("escuelas/registrar/", views.registrar_escuela, name="registrar_escuela"),
    path(
        "escuelas/editar/<int:escuela_id>/", views.editar_escuela, name="editar_escuela"
    ),
    path(
        "escuelas/eliminar/<int:escuela_id>/",
        views.eliminar_escuela,
        name="eliminar_escuela",
    ),
    # =========================================================
    # MÓDULO JUECES
    # =========================================================
    path("jueces/", views.jueces, name="jueces"),
    path("jueces/registrar/", views.registrar_juez, name="registrar_juez"),
    path("jueces/editar/<int:juez_id>/", views.editar_juez, name="editar_juez"),
    path("jueces/eliminar/<int:juez_id>/", views.eliminar_juez, name="eliminar_juez"),
    # =========================================================
    # MÓDULO ÁRBITROS
    # =========================================================
    path("arbitros/", views.arbitros, name="arbitros"),
    path("arbitros/registrar/", views.registrar_arbitro, name="registrar_arbitro"),
    path(
        "arbitros/editar/<int:arbitro_id>/", views.editar_arbitro, name="editar_arbitro"
    ),
    path(
        "arbitros/eliminar/<int:arbitro_id>/",
        views.eliminar_arbitro,
        name="eliminar_arbitro",
    ),
    # =========================================================
    # CATÁLOGOS, REPORTES Y AJUSTES
    # =========================================================
    path("puntuaciones/", views.puntuaciones, name="puntuaciones"),
    path("ajustes/", views.ajustes, name="ajustes"),
    path("soporte/", views.soporte, name="soporte"),
    # =========================================================
    # SISTEMA DE GENERACIÓN PDF
    # =========================================================
    path("generar_pdf/", views.generar_pdf_panel, name="generar_pdf"),
    path(
        "generar-pdf-descarga/<str:cintas>/<str:sexo>/",
        views.generar_pdf,
        name="generar_pdf_descarga",
    ),
    path("sede/", views.gestionar_sede, name="gestionar_sede"),
    path(
        "escuelas/<int:escuela_id>/coaches/registrar/",
        views.registrar_coach,
        name="registrar_coach",
    ),
    path("coach/editar/<int:coach_id>/", views.editar_coach, name="editar_coach"),
    path("coach/eliminar/<int:coach_id>/", views.eliminar_coach, name="eliminar_coach"),

    path('estadisticas/', peleadores_views.estadisticas_generales, name='estadisticas_generales'),
    path('peleadores-lista/', peleadores_views.listar_peleadores, name='peleadores_lista'),
    path('descargar-ficha/<int:peleador_id>/', peleadores_views.estadisticas_peleador_pdf, name='descargar_ficha_peleador'),
]