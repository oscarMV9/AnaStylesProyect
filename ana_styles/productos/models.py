from django.db import models
from django.core.exceptions import ValidationError as ModelError

# opciones en el admin con una tupla de generos
gerder_choices = [
    ('Hombre','Hoombre'),
    ('Mujer', 'Mujer'),
    ('Niño', 'Niño'),
    ('Niña', 'Niña'),
    ('Bebe','Bebe'),
    ('Unisex','Unisex'),
]

# opcines en el admin con una tupla de colores principales
color_1_choices = [
    ('Rojo', 'Rojo'),
    ('Azul', 'Azul'),
    ('Verde', 'Verde'),
    ('Amarillo', 'Amarillo'),
    ('Negro', 'Negro'),
    ('Blanco', 'Blanco'),
    ('Gris', 'Gris'),
    ('Rosa', 'Rosa'),
    ('Morado', 'Morado'),
    ('Naranja', 'Naranja'),
    ('Marrón', 'Marrón'),
    ('Celeste', 'Celeste'),
    ('Beige', 'Beige'),
    ('Turquesa', 'Turquesa'),
    ('Dorado', 'Dorado'),
    ('Plateado', 'Plateado'),
    ('Violeta', 'Violeta'),
    ('Fucsia', 'Fucsia'),
]

# opciones en el admin con una tupla de colores secundarios
color_2_choices = [
    ('Rojo', 'Rojo'),
    ('Azul', 'Azul'),
    ('Verde', 'Verde'),
    ('Amarillo', 'Amarillo'),
    ('Negro', 'Negro'),
    ('Blanco', 'Blanco'),
    ('Gris', 'Gris'),
    ('Rosa', 'Rosa'),
    ('Morado', 'Morado'),
    ('Naranja', 'Naranja'),
    ('Marrón', 'Marrón'),
    ('Celeste', 'Celeste'),
    ('Beige', 'Beige'),
    ('Turquesa', 'Turquesa'),
    ('Dorado', 'Dorado'),
    ('Plateado', 'Plateado'),
    ('Violeta', 'Violeta'),
    ('Fucsia', 'Fucsia'),
]

# opciones en el admin con una tupla de tallas
sizes = [
    ('XS', 'Extra Pequeña'),
    ('S', 'Pequeña'),
    ('M', 'Mediana'),
    ('L', 'Grande'),
    ('XL', 'Extra Grande'),
    ('XXL', 'Doble Extra Grande'),
    ('3XL', 'Triple Extra Grande'),
    ('4XL', 'Cuádruple Extra Grande'),
    ('5XL', 'Quíntuple Extra Grande'),
    ('Única', 'Talla Única'),
    ('Infantil', 'Infantil'),
    ('Bebé', 'Bebé'),
]

# clase / modelo para la tabla en la base de datos 
class Producto(models.Model):
    # campo para el nombre del producto
    name = models.CharField(max_length=100, verbose_name="nombre del producto")
    # campo para la imagen referida al producto
    image = models.ImageField(upload_to='productos/', verbose_name="imagen referenciada")
    # campo para las opciones de genero 
    gender = models.CharField(choices=gerder_choices,max_length=20, verbose_name="genero")
    # campo para las opciones del color principal
    color_1 = models.CharField(choices=color_1_choices, max_length=20, verbose_name="color 1")
    # campo para las opciones del color secundario (se puede dejar en blanco)
    color_2 = models.CharField(choices=color_2_choices, max_length=20, verbose_name="color 2", blank=True)
    # campo para las opciones de la talla
    size = models.CharField(choices=sizes, max_length=20, verbose_name="talla")
    # campo para el precio del producto
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="precio")

    def producto_atributos(self):
        return f"{self.gender}, {self.color_1}, {self.color_2}, {self.price}"

    # funcion para mostrar el registro por el nombre
    def __str__(self):
        return self.name

    # subclase para mostrar en el admin el nombre de la tabla
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        # aqui validamos con UniqueConstraint que no haya duplicado exactamente iguales
        constraints = [
            models.UniqueConstraint(
                # campos los cuales no pueden ser iguales a un registro anterior
                fields=['name','gender','color_1','color_2','size'],
                name="unique_name_gender_color_1_color_2_size_active",
            )
        ]

# clase / modelo para la tabla de Inventario que se relaciona con producto 
class Inventario(models.Model):
    # llave foranea para hacer relacion con la tabla producto
    product_related = models.ForeignKey(Producto, on_delete=models.CASCADE,related_name="inventarios", verbose_name="Producto Relacionado")
    # campo para las cantidades del producto
    amount = models.PositiveIntegerField(verbose_name="cantidades")
    # cantidades minimas permitidas en el inventario
    min_stock = models.PositiveIntegerField(default=1, verbose_name="cantidad minima permitida")
    # cantidades maximas permitidas en el inventario
    max_stock = models.PositiveIntegerField(default=100, verbose_name="cantidad maxima permitida")

    # Hacemos unas validaciones antes de guardar
    def clean(self):
        if self.amount < 0:
            raise ModelError("La cantidad no puede ser menor a 0")
        
        if self.amount < self.min_stock or self.amount > self.max_stock:
            raise ModelError("Solo se permite stock entre 1 a 100 productos")

    # funcion para mostrar por el admin el registro por el nombre del producto que hace referencia el inventario
    def __str__(self):
        return self.product_related.name
    
    # subclase para mostrar el nombre de la tabla en el admin
    class Meta:
        verbose_name = "Inventario"
        verbose_name_plural = "Inventarios"
        # Validamos con UniqueConstraint que no se ingrese otro registro de nuevo si ya existe
        constraints = [
            # el unico campo que no puede estar repetido
            models.UniqueConstraint(fields=['product_related'], name="unique_product_inventory")
        ]

