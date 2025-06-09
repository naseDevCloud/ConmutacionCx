from django.shortcuts import render, get_object_or_404
from .models import Categoria,Subcategoria,Articulo,Imagenes, PDF
# Create your views here.

def listar(request):
    articulos = Articulo.objects.filter(publico=True).order_by('id')
    imagenes = Imagenes.objects.all()
    fields = PDF.objects.filter(publico=True)
    return render(request,'articulos/list-article.html',{
        'articulos':articulos,
        'imagenes':imagenes,
        'fields':fields
    })

def categoria(request, category_id):
    categoria = get_object_or_404(Categoria, id=category_id)
    sub = Subcategoria.objects.filter(categorias=categoria)
    articulos = Articulo.objects.filter(subcategoria__in=sub,publico=True)
    fields = PDF.objects.filter(subcategoria__in=sub, publico=True)
    imagenes = Imagenes.objects.all()

    return render(request, 'categorias/list-category.html',{
        'categoria_object':categoria,
        'articulos':articulos,
        'imagenes':imagenes,
        'fields':fields
    })

def listSubcategoria(request, subcategory_id):
    sub = get_object_or_404(Subcategoria, id=subcategory_id)
    articulos = Articulo.objects.filter(subcategoria=sub, publico=True)
    imagenes = Imagenes.objects.filter(articulo_id__in=articulos)
    fields = PDF.objects.filter(subcategoria=sub, publico=True)
    
    return render(request, 'subcategorias/list-subcategoria.html',{
        'subcategoria':sub,
        'articulos':articulos,
        'imagenes':imagenes,
        'fields':fields
    })

def article(request, article_id):
    articulo = get_object_or_404(Articulo, id=article_id)
    content_relacional = Articulo.objects.filter(subcategoria = articulo.subcategoria,publico=True)
    imagenes = Imagenes.objects.filter(articulo_id=article_id).order_by('order')

    return render(request, 'articulos/detail.html',{
        'article':articulo,
        'imagenes':imagenes,
        'content_similar':content_relacional
    })
