import os

import django
from faker import Faker

# Configuración de Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "configtkd.settings")
django.setup()

from TaekScore.models import Juez

# Configuramos Faker para México para que los apellidos y estados suenen reales
fake = Faker("es_MX")


def poblar_jueces(n=10):
    print(f"Empezando la carga de {n} jueces...")

    for _ in range(n):
        # Aquí mapeamos los campos de tu modelo
        Juez.objects.create(
            nombre=fake.first_name(),
            apellido_paterno=fake.last_name(),
            apellido_materno=fake.last_name(),
            # Usamos un número de 10 dígitos para el BigIntegerField
            telefono=fake.random_number(digits=10, fix_len=True),
            # Faker puede darnos el nombre del estado directamente
            estado_localidad=fake.state(),
        )

    print(f"¡Listo! Se insertaron {n} jueces de forma organizada[cite: 10].")


if __name__ == "__main__":
    poblar_jueces(15)  # Puedes cambiar este número para el registro de datos
