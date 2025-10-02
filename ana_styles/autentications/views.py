from .models import CustomUser
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect,render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

@login_required
def home(request):
    return render(request, 'home.html')

# funcion para manerar el registro de los usuarios
def registro(request):
    # verificar que el formulario sea metodo post
    if request.method == 'POST':
        # obterner datos del formulario
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')

        # si el usuario ya existe
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "este correo ya se encuentra registrado")
            return redirect('indexPage')
        
        # si la conteseña es menor a 8 caracteres
        if len(password) < 8:
            messages.error(request, "la contraseña es muy corta")
            return redirect('indexPage')
        
        # si la confirmacion de contraseña no coincide
        if password != password_confirm:
            messages.error(request, "la contraseña no coincide intente de nuevo")
            return redirect('indexPage')
        
        # crea el usuario
        CustomUser.objects.create_user(username=username, email=email, password=password)

        # notifica que el usuario fue creado
        messages.success(request, "Usuario creado, por favor ingrese al sistema")

        # redirije al usuario al login
        return redirect('ingreso')
    
    # si no es post simplemente renderiza el formulario
    return render(request, 'registro.html')

# funcion para manejar el ingreso de los usuarios
def ingreso(request):
    # verificar que el formulario sea metodo post
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # autentucar al usuario por correo y cotraseña
        user = authenticate(email=email, password=password)

        # si el usuario es valido
        if user:
            # se logea el usuario
            login(request, user)
            messages.success(request, f"Bienvenido {user.username}")
            return redirect('indexPage')
        else:
            # en caso que no sea valido manda mensaje de error
            messages.error(request, "Ups, verifique sus credenciales")
            return redirect('ingreso')   
    return render(request, 'ingreso.html')

# funcion para cerrar sesion
def logout_view(request):
    logout(request)
    return redirect('indexPage')
