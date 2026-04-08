from django.db import models


class Materia(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nombre']
        verbose_name_plural = 'Materias'

    def __str__(self):
        return self.nombre


class Documento(models.Model):
    titulo = models.CharField(max_length=500)
    contenido = models.TextField(blank=True)
    ordenamiento = models.CharField(max_length=200, blank=True)
    jurisdiccion = models.CharField(max_length=100)
    fuente_oficial = models.CharField(max_length=300, blank=True)
    status = models.CharField(max_length=50, blank=True)
    fecha_publicacion = models.DateField(null=True, blank=True)
    fecha_ultima_reforma = models.DateField(null=True, blank=True)
    numero_paginas = models.PositiveIntegerField(default=0)
    es_escaneado = models.BooleanField(default=False)
    tiene_tablas = models.BooleanField(default=False)
    url = models.URLField(max_length=500, blank=True, default='')
    materias = models.ManyToManyField(Materia, blank=True, related_name='documentos')

    class Meta:
        ordering = ['-fecha_publicacion']
        verbose_name_plural = 'Documentos'

    def __str__(self):
        return self.titulo