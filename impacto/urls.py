from django.urls import path
from . import views

urlpatterns = [
    path('impacto-usuarios/', views.inicioImpacto, name='impacto'),
    path('json-nodos-impacto/', views.nodos),
    
]
