from django.shortcuts import render
from django.http import JsonResponse
from . models import Region, Estado, Nodos

# Create your views here.
def inicioImpacto(request):

    return render(request,'impacto.html',{
        'title':'Impacto de Usuarios'

    })

def nodos(request):
    nodos = Nodos.objects.all().values(
        'id', 'codigo_contable', 'central', 'modelo', 'serial', 'voz', 'aba',
        'estado__estado', 'estado__region__region'
    )


    return JsonResponse(list(nodos),safe=False)