from django.shortcuts import render
from productos.models import Producto

def indexPages(request):
    productos = Producto.objects.all()
    return render(request, 'inicio.html',{'productos':productos})
