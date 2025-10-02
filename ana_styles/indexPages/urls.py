from django.urls import path
from .views import indexPages

urlpatterns = [
    # ruta para la pagina de inicio (si se requiere redireccionar, sera con el nombre de la ruta)
    path('',indexPages, name='indexPage'),
]