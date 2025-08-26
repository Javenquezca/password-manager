from django.contrib import admin
from .models import Password

# Register your models here.
@admin.register(Password)
class PasswordAdmin(admin.ModelAdmin):
    list_display = ("usuario", "sitio", "username", "creado")
    search_fields = ("sitio", "username")