from django.db import models
from django.conf import settings
from cryptography.fernet import Fernet
import base64
import os

fernet = Fernet(settings.FERNET_KEY.encode())
# Create your models here.
class Password(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="passwords" #Evita el choque con auth.User.password
    )
    sitio = models.CharField(max_length=100)
    username = models.CharField(max_length=100)
    password_encrypted = models.BinaryField() #Guardamos la contraseña encriptada
    creado = models.DateTimeField(auto_now_add=True)

    def set_password (self, raw_password):
        """Encripta y guarda la contrasenha"""
        self.password_encrypted = fernet.encrypt(raw_password.encode())

    def get_password (self):
        """Desencripta y retorna la contrasenha"""
        return fernet.decrypt(self.password_encrypted).decode()

    def __str__(self):
        return f"{self.sitio} ({self.username})"
