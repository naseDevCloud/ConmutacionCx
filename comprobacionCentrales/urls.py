from django.urls import path
from . import views

urlpatterns = [
    path('comprobacion-pstn/',views.listadoComprobacion, name='comprobacion'),
    path('edit-comprobacion/', views.editar_operatividad, name='editar'),
    path('status-comprobacion/', views.statusOperatividad, name='estado'),
    path('json-centrales/', views.numeros)
]
