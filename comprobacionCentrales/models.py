from django.db import models

# Create your models here.


class Comprobacion(models.Model):
    nombre = models.CharField(max_length=100, verbose_name = 'Central')
    tecnologia =  models.CharField(max_length=10, verbose_name = 'Tecnologia')
    region = models.CharField(max_length=20, verbose_name = 'Region')
    serial = models.CharField(max_length=50, verbose_name = 'Serial')
    contestadora = models.CharField(max_length=50, verbose_name = 'Contestadora Automatica')
    operatividad = models.BooleanField(default=True, verbose_name='Operatividad')

    class Meta:
        verbose_name = 'Comprobacion'
        verbose_name_plural = 'Comprobaciones'
        

    def __str__(self):
        return self.nombre