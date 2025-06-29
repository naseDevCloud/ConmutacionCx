from django.contrib import admin
from . models import Region, Estado, Nodos

# Register your models here.

admin.site.register(Region)
admin.site.register(Estado)
admin.site.register(Nodos)