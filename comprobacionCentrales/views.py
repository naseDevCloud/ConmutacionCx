from django.shortcuts import render, redirect, get_object_or_404
from .models import Comprobacion
from django.http import JsonResponse
from django.db.models import Q
# Create your views here.

def listadoComprobacion(request):
    central = Comprobacion.objects.all()
    queryset = request.GET.get("region")

    if queryset:
        central = Comprobacion.objects.filter(
            Q(region__icontains=queryset)
        ).distinct()


    return render(request,'cambio-status.html',{
        'titulo': 'Comprobacion',
        'centrales':central
    })

def statusOperatividad(request):
    
    return render(request,'status-centrales.html',{
        'titulo':'Estado Centrales'

    })

def numeros(request):

    numero = list(Comprobacion.objects.values())

    if (len(numero)>0):
        data = {'mensaje':'exitoso', 'centrales':numero}
    else:
        data = {'mensaje': 'Fallido', 'centrales':'no encontados'}
    return JsonResponse(data, safe=False)

def editar_operatividad(request):

    if request.method=='GET':

        idCentral = request.GET.get('idCentral',None)
        ope = request.GET.get('operatividad',None)

        if not ope:
            ope = True

        central = get_object_or_404(Comprobacion,id=idCentral)
        central.operatividad = ope

        central.save()
    

    
    
    return redirect('comprobacion')