from django.contrib import admin

from .models import (
    Admin,
    Arbitro,
    Coach,
    Combate,
    Escuela,
    Juez,
    Peleador,
    Puntuacion,
    Resultado,
    SedeTorneo,
    ValoracionPuntuacion,
)

admin.site.register(ValoracionPuntuacion)
admin.site.register(Escuela)
admin.site.register(Peleador)
admin.site.register(Juez)
admin.site.register(Arbitro)
admin.site.register(Combate)
admin.site.register(Puntuacion)
admin.site.register(Resultado)
admin.site.register(SedeTorneo)
admin.site.register(Coach)
admin.site.register(Admin)
