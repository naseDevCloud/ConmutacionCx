from django.contrib import admin
from .models import Categoria, Subcategoria, Articulo, Imagenes, PDF


class articuloAdmin(admin.ModelAdmin):
    readonly_fields=('created_at','updated_at')

    def save_model(self, request, obj, form, change):
        if not obj.usuario_id:
            obj.usuario_id = request.user.id
        
        obj.save()

# Register your models here.

admin.site.register(Categoria)
admin.site.register(Subcategoria)
admin.site.register(Articulo, articuloAdmin)
admin.site.register(Imagenes)
admin.site.register(PDF)