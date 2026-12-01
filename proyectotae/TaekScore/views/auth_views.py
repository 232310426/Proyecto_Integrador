from random import randint

from django.contrib import messages
from django.contrib.auth.hashers import check_password, make_password
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render

from ..models import Admin
from .decorators import admin_required

# =========================================================
# AUTENTICACIÓN Y GESTIÓN DE PERFIL
# =========================================================


def login_view(request):
    if request.method == "POST":
        correo = request.POST.get("correo")
        pwd = request.POST.get("contrasena")
        try:
            admin = Admin.objects.get(correo=correo)
            if check_password(pwd, admin.password):
                request.session["admin_id"] = admin.id
                request.session["admin_nombre"] = admin.nombre
                return redirect("dashboard")
            else:
                messages.error(request, "Contraseña incorrecta.")
        except Admin.DoesNotExist:
            messages.error(request, "El correo no está registrado.")
    return render(request, "login.html")


def registro(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        ap_paterno = request.POST.get("apellido_paterno")
        ap_materno = request.POST.get("apellido_materno")
        correo = request.POST.get("correo")
        pwd = request.POST.get("contrasena")
        confirmar = request.POST.get("confirmar_contrasena")

        if pwd != confirmar:
            messages.error(request, "Las contraseñas no coinciden.")
        elif Admin.objects.filter(correo=correo).exists():
            messages.error(request, "Este correo ya tiene una cuenta.")
            return render(request, "registro.html")
        else:
            Admin.objects.create(
                nombre=nombre,
                apellido_paterno=ap_paterno,
                apellido_materno=ap_materno,
                correo=correo,
                password=make_password(pwd),
            )
            messages.success(request, "¡Registro exitoso! Ya puedes ingresar.")
            return redirect("login")
    return render(request, "registro.html")


def logout_view(request):
    request.session.flush()
    return redirect("login")


@admin_required
def perfil_admin(request):
    admin_id = request.session.get("admin_id")

    admin = Admin.objects.filter(id=admin_id).first()

    if not admin:
        messages.error(request, "Sesión no encontrada. Inicia sesión nuevamente.")
        return redirect("login")

    return render(request, "perfil.html", {"admin": admin})


@admin_required
def editar_perfil_admin(request):

    admin_id = request.session.get("admin_id")

    admin = get_object_or_404(Admin, id=admin_id)

    if request.method == "POST":

        admin.nombre = request.POST.get("nombre")
        admin.apellido_paterno = request.POST.get("apellido_paterno")
        admin.apellido_materno = request.POST.get("apellido_materno")
        admin.correo = request.POST.get("correo")
        admin.telefono = request.POST.get("telefono")
        admin.localidad = request.POST.get("localidad")

        avatar = request.POST.get("avatar")

        if avatar:
            admin.avatar = avatar

        admin.save()

        request.session["admin_nombre"] = admin.nombre
        request.session.modified = True

        messages.success(request, "¡Perfil actualizado correctamente!")

        return redirect("perfil")

    return render(request, "editarPerfil.html", {"admin": admin})


@admin_required
def eliminar_cuenta_admin(request):
    admin_id = request.session.get("admin_id")
    if request.method == "POST":
        admin = get_object_or_404(Admin, id=admin_id)
        admin.delete()
        request.session.flush()
        return redirect("perfilEliminado")
    return render(request, "confirmarEliminarPerfil.html")


def recuperarContraseña(request):
   
    if request.GET.get("reset") == "true":
        for key in ["recuperar_paso", "correo_a_recuperar", "codigo_recuperacion"]:
            request.session.pop(key, None)
        return redirect("recuperar_contrasena")

    paso = request.session.get("recuperar_paso", 1)

    if request.method == "POST":
        if paso == 1:
            correo = request.POST.get("correo_verificar")
            if Admin.objects.filter(correo=correo).exists():
                codigo = randint(100000, 999999)
                request.session.update(
                    {
                        "codigo_recuperacion": str(codigo),
                        "correo_a_recuperar": correo,
                        "recuperar_paso": 2,
                    }
                )

              
                html_msg = f"""
                <div style="font-family: sans-serif; max-width: 500px; margin: auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
                    <h2 style="color: #2c3e50;">Recuperación de contraseña - TAESCORE</h2>
                    <p>Hola, hemos recibido una solicitud para restablecer tu cuenta.</p>
                    <div style="background: #f4f4f4; padding: 15px; text-align: center; font-size: 24px; font-weight: bold; letter-spacing: 5px;">
                        {codigo}
                    </div>
                </div>
                """
                send_mail(
                    "Código de recuperación - TAESCORE",
                    f"Tu código es: {codigo}",
                    None,
                    [correo],
                    html_message=html_msg,
                )
                messages.success(request, "Código enviado a tu correo.")

                return redirect(
                    "recuperar_contrasena"
                )
            else:
                messages.error(request, "Correo no registrado.")

        elif paso == 2:
            codigo_ingresado = request.POST.get("codigo")
            codigo_guardado = request.session.get("codigo_recuperacion")
            if codigo_ingresado == codigo_guardado:
                request.session["recuperar_paso"] = 3
                return redirect(
                    "recuperar_contrasena"
                )
            else:
                messages.error(request, "Código incorrecto.")

        elif paso == 3:
            nueva, confirmar = request.POST.get("nueva_password"), request.POST.get(
                "confirmar_password"
            )
            if nueva == confirmar:
                admin = Admin.objects.get(
                    correo=request.session.get("correo_a_recuperar")
                )
                admin.password = make_password(nueva)
                admin.save()
                for key in [
                    "recuperar_paso",
                    "correo_a_recuperar",
                    "codigo_recuperacion",
                ]:
                    request.session.pop(key, None)
                messages.success(request, "Contraseña actualizada con éxito.")
                return redirect("login")
            else:
                messages.error(request, "Las contraseñas no coinciden.")

    return render(request, "recuperarContraseña.html", {"paso": paso})
