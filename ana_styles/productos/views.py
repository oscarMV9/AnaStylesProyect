from django.shortcuts import render
from .models import Producto, Inventario

def productos_por_talla(request):
    productos_M = Inventario.objects.filter(product_related__size__iexact='M')
    productos_L = Inventario.objects.filter(product_related__size__iexact='L')
    productos_XL = Inventario.objects.filter(product_related__size__iexact='XL')
    productos_hombre = Inventario.objects.filter(product_related__gender__iexact='Hombre')

    context = {
        'productos_talla_m': productos_M,
        'productos_talla_l': productos_L,
        'productos_talla_xl':productos_XL,
        'productos_hombre':productos_hombre,
    }
    return render(request, 'productos.html',context)
