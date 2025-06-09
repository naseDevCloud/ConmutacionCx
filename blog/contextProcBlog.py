from blog.models  import Categoria, Subcategoria, Articulo, PDF
from django.db.models import Q

def get_subcategory(request):

    articulo = Articulo.objects.filter(publico=True).values_list('subcategoria', flat=True),
    pdf = PDF.objects.filter(publico=True).values_list('subcategoria', flat=True)
    subcategory = Subcategoria.objects.filter(Q(id__in=articulo)|Q(id__in=pdf)).values_list('id','nombre','categorias')
    subquery = Subcategoria.objects.filter(Q(id__in=articulo)|Q(id__in=pdf)).values_list('categorias')
    categoria = Categoria.objects.filter(id__in=subquery).values_list('id','nombre')
    
    
    return{
        'categoria':categoria,
        'subcategory' : subcategory
    }