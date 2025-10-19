from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model

# Aqui traemos el modelo de usuarios y se guarda en una variable
User = get_user_model()

# vista para ver el apartado del perfil
@login_required
def profile_view(request):
    # traemos todos los datos del usuario logeago guardado en una variable
    usuario = request.user
    # renderizamos el html y para traer datos del backend usamos la palabra "usuario" junto con el dato
    return render(request, 'perfil.html', {'usuario':usuario})

# vista para renderizar el formulario de edicion de perfil
@login_required
def edit_profile(request):

    # traemos todos los datos del usuario logueado
    user = request.user
    # si el formulario es metodo post
    if request.method == 'POST':
        # traemos todos lo datos solicitados en el form "en caso de dejar uno limpio el dato anterior no se pierde"
        username = request.POST.get('username', user.username) or user.username
        email = request.POST.get('email', user.email) or user.email
        adress = request.POST.get('adress', user.adress) or user.adress
        phone = request.POST.get('phone', user.phone) or user.phone       

        # si se llega a ingresar un correo ya usado por otro usuario manda error
        if User.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(request, "El correo ya está en uso por otro usuario.")
            return render(request, 'editar_perfil.html', {'user': user})

        # los datos ingresados se remplazan desde el formulario hasta el backend
        user.username = username
        user.email = email
        user.adress = adress
        user.phone = phone
        # verificamos que uno de los campos sea una imagen
        if request.FILES.get('profile_photo'):
            user.profile_photo = request.FILES['profile_photo']
        
        # guardamos los registros
        user.save()
        # mandamos un mensaje satisfactorio
        messages.success(request, "Perfil Actualizado Correctamente.")
        return redirect('edit_profile')
    
    return render(request, 'editar_perfil.html', {'user':request.user})