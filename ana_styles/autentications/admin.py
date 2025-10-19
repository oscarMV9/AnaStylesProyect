from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# registramos el modelo de usuario customizado
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    # list display es para mostrar cada campo en el admin de Django
    list_display = ("username", "email", "phone", "adress", "is_staff", "is_active")
    # en cada registro tendremos la opcion de ver los campos customizados y editarlos
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('phone', 'adress', 'profile_photo')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('phone', 'addres', 'profile_photo')}),
    )

# Register your models here.
