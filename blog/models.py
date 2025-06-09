from django.db import models
from ckeditor.fields import RichTextField
from django.contrib.auth.models import User
# Create your models here.

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Categoria")
    detalles = models.CharField(max_length=100, verbose_name="Detalles")
    created_at= models.DateTimeField(auto_now_add=True, verbose_name="Creado el:")

    class Meta:
        verbose_name = 'Categoría'
        verbose_name = 'Categorías'

    def __str__(self):
        return self.nombre

class Subcategoria(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Subcategoria")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Creado el:")
    categorias = models.ForeignKey(Categoria, verbose_name="Categoría", on_delete=models.PROTECT)
    class Meta:
        verbose_name = 'Subcategoría'
        verbose_name = 'Subcategorías'

    def __str__(self):
        return self.nombre


class Articulo(models.Model):
    titulo = models.CharField(max_length= 150, verbose_name="Titulo")
    contenido = RichTextField(verbose_name="Contenido")
    publico = models.BooleanField(verbose_name="¿Publicado?")
    usuario = models.ForeignKey(User, editable=False, verbose_name='Usuario', on_delete=models.CASCADE)
    subcategoria = models.ForeignKey(Subcategoria, verbose_name='Subcategoria', on_delete=models.PROTECT) 
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Creado el')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Actualizado el')

    class Meta:
        verbose_name = 'Articulo'
        verbose_name_plural = 'Articulos'
        ordering = ['-created_at']

    def __str__(self):
        return self.titulo
    
class Imagenes(models.Model):
    articulo_id = models.ForeignKey(Articulo, verbose_name='Nombre del articulo', on_delete=models.CASCADE)
    imagen = models.ImageField(verbose_name="Imagen", upload_to="imagenes del articulos")
    descripcion =  models.CharField(max_length=100, verbose_name="descripcion", blank=True)
    order = models.IntegerField(default=0, verbose_name='Orden de Imagenes')
    class Meta:
        verbose_name = 'Imagen'
        verbose_name_plural = 'Imagenes'

    def __str__(self):
        return f"imagen_Articulo: {self.articulo_id.titulo}"

class PDF(models.Model):
    titulo = models.CharField(max_length= 150, verbose_name="Titulo")
    field = models.FileField(verbose_name="PDF", upload_to='pdfs')
    publico = models.BooleanField(verbose_name="¿Publicado?")
    subcategoria = models.ForeignKey(Subcategoria, verbose_name='Subcategoria', on_delete=models.PROTECT) 

    class Meta:
        verbose_name = 'Archivo'
        verbose_name_plural = 'Archivos'
        ordering = ['publico']

    def __str__(self):
        return self.titulo