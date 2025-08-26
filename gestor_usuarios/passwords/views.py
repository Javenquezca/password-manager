from pydoc import plain
import time

from django.contrib.auth import authenticate
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PasswordForm
from .models import Password
from usuarios.models import Usuario


@login_required
def dashboard(request):
    passwords = Password.objects.filter(usuario=request.user).order_by("-creado")
    return render(
        request,
        "usuarios/dashboard.html",
        {"passwords": passwords, "username": request.user.username},
    )


@login_required
def add_password(request):
    if request.method == "POST":
        form = PasswordForm(request.POST)
        if form.is_valid():
            password_obj = form.save(commit=False)
            password_obj.usuario = request.user  # <- Aquí se asigna el dueño automáticamente
            password_obj.set_password(form.cleaned_data["password"])  # Encripta la contraseña
            password_obj.save()
            print(Password.objects.all())
            messages.success(request, "Contraseña guardada correctamente.")
            return redirect("passwords:list_passwords")
    else:
        form = PasswordForm()

    return render(request, "passwords/add_password.html", {"form": form})


@login_required
def edit_password(request, pk: int):
    entry = get_object_or_404(Password, pk=pk, usuario=request.user)

    if request.method == "POST":
        sitio = request.POST.get("sitio", "").strip()
        username = request.POST.get("username", "").strip()
        password_plain = request.POST.get("password", "")

        if not sitio or not username:
            messages.error(request, "Sitio y usuario son obligatorios.")
            return render(request, "passwords/edit_password.html", {"entry": entry, "sitio": sitio, "username":username})

        entry.sitio = sitio
        entry.username = username

        if password_plain: #Solo actualiza si el usuario ingreso algo
            entry.set_password(password_plain)

        entry.save()
        messages.success(request, "Entrada actualizada.")
        return redirect("passwords:dashboard")

    return render(request, "passwords/edit_password.html", {"entry": entry})


@login_required
def delete_password(request, pk: int):
    entry = get_object_or_404(Password, pk=pk, usuario=request.user)
    entry.delete()
    messages.success(request, "Contraseña eliminada.")
    return redirect("passwords:dashboard")

@login_required
def list_passwords(request):
    passwords = Password.objects.filter(usuario=request.user)
    return render(
        request,
        "passwords/list_passwords.html",
        {"passwords": passwords}
        )

@login_required
def show_password(request, pk: int):
    entry = get_object_or_404(Password, pk=pk, usuario=request.user)
    plain = entry.get_password()

    #if not request.session.get(f"verified_{entry.pk}"):
    #    return redirect("passwords:verify_identity", pk=entry.pk)

    verified_time = request.session.get(f"verified_{entry.pk}")

    if not verified_time or time.time() - verified_time > 15:
        return redirect("passwords:verify_identity",pk=entry.pk)

    return render(request,"passwords/show_password.html",{"entry": entry,
                                                          "password_plain":plain
                                                          })

@login_required
def verify_identity(request, pk):
    entry = get_object_or_404(Password, pk=pk, usuario=request.user)

    if request.method == "POST":
        password = request.POST.get("password")
        user = authenticate(username=request.user.username, password=password)

        if user:
            #Aqui guardamos en la sesion que ya se verifico
            request.session[f"verified_{entry.pk}"] = time.time()
            return redirect("passwords:show_password", pk=entry.pk)
        else:
            messages.error(request,"Contraseña incorrecta. Intente nuevamente.")

    return render(request,"passwords/verify_identity.html",{"entry":entry})