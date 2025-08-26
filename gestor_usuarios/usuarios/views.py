from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from passwords.models import Password



def logout_view(request):
    auth_logout(request)
    return redirect("home")


# Create your views here.
def home(request):
    return render(request, "usuarios/index.html")

def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        if User.objects.filter(username=username).exists():
            return render(request, "usuarios/register.html", {"mensaje": "❌ Usuario ya existe"})

        user = User(username=username)
        user.set_password(password)  # 🔑 encripta usando Django
        user.save()

        return render(request, "usuarios/register.html", {"mensaje": "✅ Usuario registrado"})

    return render(request,"usuarios/register.html")

def login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)  # 🔑 Django gestiona la sesión
            return redirect("usuarios:dashboard")
        else:
            return render(request, "usuarios/login.html", {"mensaje": "❌ Usuario o contraseña incorrectos"})

    return render(request,"usuarios/login.html")

@login_required(login_url="home")
def dashboard(request):
    passwords = Password.objects.filter(usuario=request.user)
    return render(
        request,
        "usuarios/dashboard.html",
        {"user": request.user, "passwords": passwords},
    )

def logout(request):
    auth_logout(request)
    return redirect("usuarios:home")