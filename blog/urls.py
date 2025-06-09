from django.urls import path
from . import views

urlpatterns = [
    path('listado-articulos/', views.listar, name='listado'),
    path('listado-categorias/<int:category_id>', views.categoria, name= 'categoriaPage'),
    path('listado-subcategorias/<int:subcategory_id>', views.listSubcategoria, name= 'subPage'),
    path('articulo-detallado/<int:article_id>', views.article, name= 'articuloDetail')
   
]
