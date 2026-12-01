# TaekScore – Sistema Integral de Gestión para Torneos de Taekwondo

## Descripción del proyecto

**TaekScore** es un sistema de información desarrollado para facilitar la administración, organización y gestión de torneos de taekwondo. Su propósito principal es digitalizar y optimizar los procesos relacionados con la organización de competencias, el registro de participantes, la administración de combates y el control de puntuaciones.

El sistema busca sustituir los procesos manuales de registro y control de resultados por una plataforma centralizada, permitiendo que los administradores, árbitros y jueces realicen sus actividades de manera organizada y eficiente.

Además, cuenta con funcionalidades para gestionar los torneos, programar combates, registrar puntuaciones y consultar resultados, incluyendo un panel público para visualizar información de las competencias.

## Objetivo general

Desarrollar un sistema integral de gestión para torneos de taekwondo que permita administrar participantes, competencias, combates y puntuaciones mediante una plataforma web, mejorando el control de la información y facilitando el desarrollo de los eventos deportivos.

## Funcionalidades principales

El sistema contempla los siguientes módulos:

- **Autenticación y control de usuarios:** acceso al sistema mediante credenciales y administración de roles.
- **Gestión de administradores:** administración de los usuarios responsables de organizar los torneos.
- **Gestión de torneos:** creación, configuración y administración de competencias.
- **Registro de escuelas y peleadores:** almacenamiento y organización de los participantes registrados.
- **Gestión de árbitros y jueces:** administración del personal encargado de supervisar y evaluar los combates.
- **Programación de combates:** organización de enfrentamientos y asignación de sedes o ubicaciones.
- **Control de puntuaciones:** registro de las puntuaciones realizadas durante los combates.
- **Registro de resultados:** almacenamiento de los resultados obtenidos en cada enfrentamiento.
- **Administración de podios:** organización de los resultados finales de las competencias.
- **Panel público:** visualización de información relacionada con los torneos y sus resultados.

## Tecnologías utilizadas

El proyecto utiliza las siguientes tecnologías y herramientas:

| Tecnología | Descripción |
|---|---|
| Python | Lenguaje de programación principal. |
| Django | Framework para el desarrollo de la aplicación web. |
| Django Channels | Administración de funcionalidades de comunicación asíncrona. |
| Daphne | Servidor ASGI para ejecutar la aplicación. |
| Redis | Administración de canales y comunicación en tiempo real. |
| MySQL | Sistema gestor de bases de datos. |
| HTML5 | Estructura de las interfaces web. |
| CSS3 | Diseño y estilos de las interfaces. |
| JavaScript | Funcionalidades e interactividad del sistema. |
| Bootstrap 5 | Diseño de interfaces adaptables. |
| Git | Control de versiones. |
| GitHub | Almacenamiento y colaboración del código fuente. |

## Módulos del sistema

La estructura funcional de TaekScore se organiza de la siguiente manera:

**1. Administración**
- Administración general del sistema.
- Gestión de usuarios y permisos.
- Control de torneos.

**2. Organización de torneos**
- Creación y configuración de torneos.
- Registro de escuelas y peleadores.
- Asignación de árbitros y jueces.
- Organización de sedes y combates.

**3. Control de combates**
- Consulta de enfrentamientos programados.
- Registro de puntuaciones.
- Supervisión de los combates.
- Almacenamiento de resultados.

**4. Resultados y visualización**
- Consulta de resultados.
- Organización de posiciones.
- Generación de podios.
- Visualización pública de información.

## Modelo general de información

El sistema contempla diferentes entidades para mantener organizada la información de los torneos y sus participantes.

Entre las principales entidades se encuentran:

- **Admin:** administra el sistema y los torneos.
- **Torneo:** almacena la información de cada competencia.
- **Peleador:** contiene los datos de los participantes.
- **Escuela:** representa las instituciones deportivas a las que pertenecen los peleadores.
- **Combate:** almacena la información de los enfrentamientos.
- **Árbitro:** representa al responsable de supervisar los combates.
- **Juez:** registra las evaluaciones correspondientes.
- **Puntuación:** almacena los puntos registrados durante los enfrentamientos.
- **Valoración de puntuación:** contiene los valores utilizados para evaluar las acciones.
- **Resultado:** almacena los resultados de los combates.

Las relaciones entre estas entidades permiten mantener la integridad y organización de los datos.

## Requisitos previos

Para instalar y ejecutar el proyecto se recomienda contar con:

- Python 3.12 o una versión compatible con las dependencias del proyecto.
- MySQL Server.
- Redis Server.
- Git.
- Visual Studio Code (opcional).

**Nota:** Las versiones necesarias pueden variar dependiendo de las dependencias y configuración utilizadas en el repositorio.

## Instalación y ejecución

Sigue los siguientes pasos para ejecutar el proyecto de manera local.

### 1. Clonar el repositorio

Abre una terminal y ejecuta:

```bash
git clone https://github.com/USUARIO/REPOSITORIO.git
```

### 2. Entrar a la carpeta del proyecto

```bash
cd REPOSITORIO
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

En Git Bash:

```bash
source venv/Scripts/activate
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Configurar la base de datos

Configura los datos de conexión a MySQL de acuerdo con los parámetros establecidos en el proyecto.

También verifica que el servicio de Redis esté instalado y funcionando si se utiliza para la comunicación mediante Django Channels.

### 7. Ejecutar las migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Crear un superusuario

```bash
python manage.py createsuperuser
```

### 9. Iniciar el servidor

Para ejecutar la aplicación mediante Daphne:

```bash
daphne configtkd.asgi:application
```

También puedes utilizar el servidor de desarrollo de Django para las pruebas habituales:

```bash
python manage.py runserver
```

Una vez iniciado el servidor, accede desde tu navegador a:

```text
http://127.0.0.1:8000/
```

## Seguridad y configuración

Para ejecutar el proyecto correctamente, es necesario configurar las variables de entorno y los datos de conexión correspondientes.

Se recomienda no publicar información sensible dentro del repositorio, como:

- Contraseñas de bases de datos.
- Claves secretas de Django.
- Credenciales de usuarios.
- Configuraciones privadas del servidor.

Los archivos de configuración local deben mantenerse fuera del control de versiones mediante `.gitignore`.

## Pruebas del sistema

Durante el desarrollo de TaekScore se consideran pruebas para verificar el funcionamiento y la calidad del sistema.

Entre ellas se encuentran:

- **Pruebas funcionales:** permiten comprobar que las funcionalidades del sistema respondan correctamente a las acciones del usuario.
- **Pruebas de compatibilidad:** permiten verificar que la aplicación pueda ejecutarse correctamente en diferentes navegadores y entornos compatibles.
- **Pruebas de validación:** permiten comprobar que los datos ingresados cumplan con las condiciones establecidas.
- **Pruebas de integración:** permiten verificar la comunicación y funcionamiento conjunto de los diferentes módulos.

## Metodología de desarrollo

Para el desarrollo del proyecto se utiliza la **metodología de desarrollo en cascada (Waterfall)**, debido a que permite organizar el trabajo mediante etapas secuenciales.

Las etapas contempladas son:

1. Análisis de requerimientos.
2. Diseño del sistema.
3. Desarrollo e implementación.
4. Pruebas del software.
5. Entrega y documentación.

El proyecto contempla un periodo de desarrollo de cuatro meses.

## Equipo de desarrollo

Proyecto desarrollado como parte del Proyecto Integrador de la carrera de Ingeniería Informática.

**Institución:** Tecnológico Nacional de México – Instituto Tecnológico Superior de Lerdo.

**Carrera:** Ingeniería Informática.

**Proyecto:** TaekScore – Sistema Integral de Gestión para Torneos de Taekwondo.

## Estado del proyecto

**En desarrollo.**

El sistema se encuentra en proceso de desarrollo e integración de sus diferentes módulos y funcionalidades.

## Licencia

Este proyecto fue desarrollado con fines académicos como parte del Proyecto Integrador de Ingeniería Informática. Los términos de uso, distribución y modificación deberán establecerse de acuerdo con la licencia que se incorpore al repositorio.

---

**TaekScore – Gestión y control de torneos de taekwondo.**
