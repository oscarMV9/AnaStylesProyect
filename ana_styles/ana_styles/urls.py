from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# creamos las urls para el software
urlpatterns = [
    # url para el administrador
    path('admin/', admin.site.urls),
    # url para las paginas estaticas
    path('', include('indexPages.urls')),
    # url para las autenticaciones
    path('usuarios/',include('autentications.urls')),
    # url para el perfil
    path('',include('perfil.urls')),
    path('',include('productos.urls'))
] 

# en la ruta principal del proyecto, ponemos esto para servir archivos estaticos por ejemplo imgs
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
