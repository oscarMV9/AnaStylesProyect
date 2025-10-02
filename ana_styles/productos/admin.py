from django.contrib import admin
from .models import Producto, Inventario
from django.contrib import messages

# subclase para registrar la tabla de productos
class ProductoAdmin(admin.ModelAdmin):
    # mostramos los campos que sean visiblen en el admin
    list_display = ("name", "gender", "color_1", "color_2", "size", "price")
# registramos la clase y el modelo
admin.site.register(Producto,ProductoAdmin)

# subclase para registrar la tabla de inventario
class InventarioAdmin(admin.ModelAdmin):
    # mostramos los campos que sean visibles en el admin
    list_display = ("product_related","producto_atributos","amount", "min_stock", "max_stock","alerta_stock")

    # creamos una alerta de stock bajo
    def alerta_stock(self, obj):
        if obj.amount <= obj.min_stock + 5:
            return "Stock Bajo Por Favor avastecer"
        return "Ok"
    alerta_stock.short_description = 'Alerta'
    
    # creamos una descripcion del producto referenciado
    def producto_atributos(self, obj):
        return obj.product_related.producto_atributos()
    producto_atributos.short_description = "Atributos del Producto"

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if obj.amount <= obj.min_stock + 1:
            messages.warning(request, f"stock bajo para el producto {obj.id} unidades minimas: {obj.min_stock}")
# registramos la clase y el modelo
admin.site.register(Inventario,InventarioAdmin)