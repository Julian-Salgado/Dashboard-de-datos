from django.contrib import admin
from .models import Documento, Materia


@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ['nombre']
    search_fields = ['nombre']


@admin.register(Documento)
class DocumentoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'jurisdiccion', 'status', 'fecha_publicacion']
    list_filter = ['jurisdiccion', 'status', 'materias']
    search_fields = ['titulo', 'contenido']
    date_hierarchy = 'fecha_publicacion' 