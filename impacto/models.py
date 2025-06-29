from django.db import models

# Create your models here.


class Region(models.Model):
    region = models.CharField(unique=True, max_length=50, verbose_name='Region')  

    class Meta:
        verbose_name = 'Region'
        verbose_name_plural = 'Regiones'

    def __str__(self):
        return self.region
    
class Estado(models.Model):
    region = models.ForeignKey(Region, verbose_name="Regiones", on_delete=models.CASCADE)
    estado = models.CharField(max_length=50, verbose_name='Estado')
    

    class Meta:
        verbose_name = 'Estado'
        verbose_name_plural = 'Estados'

    def __str__(self):
        return self.estado


class Nodos(models.Model):
    central = models.CharField(max_length=100, verbose_name="Central")
    codigo_contable = models.CharField(max_length=15, verbose_name="Codigo Contable")
    modelo = models.CharField(max_length=100, verbose_name="Modelo")
    estado = models.ForeignKey(Estado, verbose_name="Estado", on_delete=models.CASCADE)
    serial = models.CharField(max_length=50, verbose_name="Serial(es)")
    dsw = models.CharField(max_length=10, verbose_name="DSW cercano")
    asw = models.CharField(max_length=10, verbose_name="ASW cercano", blank=True)
    voz = models.IntegerField(default=0, verbose_name="Servicios de Voz")
    aba = models.IntegerField(default=0, verbose_name="Servicios de Aba")

    class Meta:
        verbose_name = 'Central'
        verbose_name_plural = 'Centrales'

    def __str__(self):
        return self.central