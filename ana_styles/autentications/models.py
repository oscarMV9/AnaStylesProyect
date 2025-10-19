from django.db import models
from django.contrib.auth.models import AbstractUser

# modelo de usuario customizado utilizando abstactUser para agregar mas campos
class CustomUser(AbstractUser):
    # pedimos nombre de usuaio
    username = models.CharField(max_length=150, unique=False, verbose_name='nombre de usuario')
    # pedimos correo (este valor tendra que ser unico para el inicio de sesion)
    email = models.EmailField(unique=True, verbose_name='correo electronico')
    # pedimos un numero de telefono (se puede dejar en blanco para editar despues)
    phone = models.CharField(max_length=10, blank=True, null=True, verbose_name='numero de telefono')
    # pedimos direccion para las entregas o como dato relevante
    adress = models.CharField(max_length=30, blank=True, null=True, verbose_name='direccion')
    # pedimos una foto de perfil 
    profile_photo = models.ImageField(upload_to='perfiles/', blank=True, null=True)

    # como django pide username como campo de autenticaciones se remplaza con email
    USERNAME_FIELD = 'email'
    # ahora requerimos que la variable anterior sea requerido
    REQUIRED_FIELDS = ['username']

    # para mostrar en el administrador cada registro por email (por lo que es unico)
    def __str__(self):
        return self.email

# Create your models here.
