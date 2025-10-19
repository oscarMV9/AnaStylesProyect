from django.urls import path
from .views import productos_por_talla

urlpatterns = [
    path('productos/', productos_por_talla, name='productos'),
]