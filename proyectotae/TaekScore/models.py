# =========================================================
# ADMINISTRADORES
# =========================================================
from django.db import models


class Admin(models.Model):
    
    nombre = models.CharField(max_length=100)
    apellido_paterno = models.CharField(max_length=100)
    apellido_materno = models.CharField(max_length=100)
    correo = models.EmailField(max_length=100, unique=True)
    password = models.CharField(max_length=200)

    avatar = models.CharField(max_length=50, default="avatar1.png")
    telefono = models.CharField(max_length=20, null=True, blank=True)
    localidad = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = "admin"

    def __str__(self):
        return f"{self.nombre} {self.apellido_paterno}"


# =========================================================
# VALORACIÓN DE TÉCNICAS
# =========================================================
class ValoracionPuntuacion(models.Model):
    tecnica = models.CharField(
        max_length=50
    )  # Ej. "Patada Peto", "Patada Casco", "Giro"
    puntos = models.IntegerField()

    def __str__(self):
        return f"{self.tecnica} (+{self.puntos})"


# =========================================================
# ESCUELAS
# =========================================================
class Escuela(models.Model):
    nombre_escuela = models.CharField(max_length=100)
    municipio = models.CharField(max_length=100)
    estado = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    correo = models.EmailField(null=True, blank=True)

    def __str__(self):
        return self.nombre_escuela


# =========================================================
# PELEADORES
# =========================================================
class Peleador(models.Model):
    SEXO_CHOICES = [
        ("M", "Masculino"),
        ("F", "Femenino"),
    ]

    nombre = models.CharField(max_length=100)
    apellido_paterno = models.CharField(max_length=100)
    apellido_materno = models.CharField(max_length=100, null=True, blank=True)
    fecha_nacimiento = models.DateField()
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    peso = models.DecimalField(max_digits=5, decimal_places=2)
    cinta = models.CharField(max_length=50)  # Ej. "Blanca", "Negra 1er Dan"
    escuela = models.ForeignKey(Escuela, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} {self.apellido_paterno} ({self.cinta} - {self.peso}kg)"

    class Meta:
        db_table = "taekscore_peleador"
       #  managed = False

# =========================================================
# JUECES (Los de esquina con control de videojuegos)
# =========================================================
class Juez(models.Model):
    nombre = models.CharField(max_length=100)
    apellido_paterno = models.CharField(max_length=100)
    apellido_materno = models.CharField(max_length=100, null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    correo = models.EmailField(null=True, blank=True)

    def __str__(self):
        return f"Juez: {self.nombre} {self.apellido_paterno}"


# =========================================================
# ÁRBITROS (El réferi central que está dentro del área)
# =========================================================
class Arbitro(models.Model):
    nombre = models.CharField(max_length=100)
    apellido_paterno = models.CharField(max_length=100)
    apellido_materno = models.CharField(max_length=100, null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    correo = models.EmailField(null=True, blank=True)

    def __str__(self):
        return f"Árbitro: {self.nombre} {self.apellido_paterno}"


# =========================================================
# COMBATES (Mejorado para estadísticas y emparejamientos)
# =========================================================
class Combate(models.Model):
    ESTADO_CHOICES = [
        ("PENDIENTE", "Pendiente en Llave"),
        ("EN_CURSO", "En Área de Pelea"),
        ("FINALIZADO", "Terminado"),
    ]

    fecha = models.DateTimeField(
        null=True, blank=True
    ) 
    peleador_azul = models.ForeignKey(
        Peleador, related_name="azul", on_delete=models.CASCADE
    )
    peleador_rojo = models.ForeignKey(
        Peleador, related_name="rojo", on_delete=models.CASCADE
    )

    
    arbitro_central = models.ForeignKey(
        Arbitro, on_delete=models.SET_NULL, null=True, blank=True
    )

    
    estado_combate = models.CharField(
        max_length=20, choices=ESTADO_CHOICES, default="PENDIENTE"
    )
    duracion_total_segundos = models.IntegerField(
        default=0
    )  

    
    fase_torneo = models.CharField(
        max_length=50, default="Eliminatorias"
    )  
    numero_grafica = models.IntegerField(
        default=1
    )  

    archivo_pdf = models.FileField(upload_to="reportes/", null=True, blank=True)

    def __str__(self):
        return f"[{self.fase_torneo}] {self.peleador_rojo} vs {self.peleador_azul}"


# =========================================================
# PUNTUACIONES
# =========================================================
class Puntuacion(models.Model):
    combate = models.ForeignKey(
        Combate, on_delete=models.CASCADE, related_name="puntos"
    )
    peleador = models.ForeignKey(Peleador, on_delete=models.CASCADE)
    juez = models.ForeignKey(Juez, on_delete=models.CASCADE)
    valoracion = models.ForeignKey(ValoracionPuntuacion, on_delete=models.CASCADE)
    es_penalizacion = models.BooleanField(
        default=False
    )  

    
    num_round = models.IntegerField(default=1) 
    segundo_exacto = models.IntegerField(
        default=0
    )  

    ts = models.DateTimeField()  

    def __str__(self):
        tipo = "Penalización" if self.es_penalizacion else "Punto"
        return f"{tipo} para {self.peleador.nombre} - R{self.num_round} ({self.segundo_exacto}s)"


# =========================================================
# RESULTADOS
# =========================================================
class Resultado(models.Model):
    combate = models.OneToOneField(Combate, on_delete=models.CASCADE)
    ganador = models.ForeignKey(Peleador, on_delete=models.CASCADE)
    metodo_victoria = models.CharField(
        max_length=50
    )  
    observaciones = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Ganador: {self.ganador} por {self.metodo_victoria}"

# =========================================================
# SEDE DEL TORNEO
# =========================================================
class SedeTorneo(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre de la Sede")
    direccion = models.CharField(max_length=255, verbose_name="Dirección")
    fecha_evento = models.DateField(verbose_name="Fecha del Torneo")
    encargado = models.CharField(max_length=150, verbose_name="Responsable")
    es_sede_activa = models.BooleanField(
        default=False, verbose_name="¿Es la sede activa del semestre?"
    )

    def __str__(self):
        return f"{self.nombre} ({self.fecha_evento})"


# =========================================================
# COACHES
# =========================================================
class Coach(models.Model):
    ROL_CHOICES = [
        ("PRINCIPAL", "Coach Principal"),
        ("AUXILIAR", "Coach Auxiliar"),
        ("PREPARADOR", "Preparador Físico"),
    ]
    rol = models.CharField(max_length=50, choices=ROL_CHOICES, default="PRINCIPAL")
    escuela = models.ForeignKey(
        Escuela, on_delete=models.CASCADE, related_name="coaches"
    )
    nombre = models.CharField(max_length=100)
    apellido_paterno = models.CharField(max_length=100)
    apellido_materno = models.CharField(max_length=100, null=True, blank=True)
    telefono = models.CharField(max_length=15, blank=False, null=False)

    def __str__(self):
        return f"{self.nombre} {self.apellido_paterno} - {self.escuela.nombre_escuela}"

    class Meta:
        db_table = "taekscore_coach"
