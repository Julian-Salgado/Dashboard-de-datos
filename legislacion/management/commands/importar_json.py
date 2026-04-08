import json
import glob
import os
from datetime import datetime
from django.core.management.base import BaseCommand
from legislacion.models import Documento, Materia


class Command(BaseCommand):
    help = 'Importa documentos legislativos desde archivos JSON'

    def add_arguments(self, parser):
        parser.add_argument(
            'ruta',
            type=str,
            help='Ruta a la carpeta "datos" con subcarpetas por estado'
        )

    def parse_fecha(self, fecha_str):
        if not fecha_str:
            return None
        formatos = [
            '%Y-%m-%d',
            '%d/%m/%Y',
            '%d-%m-%Y',
            '%Y/%m/%d',
        ]
        for fmt in formatos:
            try:
                return datetime.strptime(fecha_str, fmt).date()
            except (ValueError, TypeError):
                continue
        return None

    def handle(self, *args, **options):
        ruta = options['ruta']
        archivos = glob.glob(os.path.join(ruta, '**', '*.json'), recursive=True)

        if not archivos:
            self.stdout.write(self.style.ERROR(f'No se encontraron JSONs en: {ruta}'))
            return

        self.stdout.write(f'Encontrados {len(archivos)} archivos JSON')

        creados = 0
        errores = 0

        for archivo in archivos:
            try:
                with open(archivo, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                doc, created = Documento.objects.get_or_create(
                    titulo=data.get('titulo', ''),
                    jurisdiccion=data.get('jurisdiccion', ''),
                    defaults={
                        'contenido': data.get('Contenido', data.get('contenido', '')),
                        'ordenamiento': data.get('ordenamiento', ''),
                        'fuente_oficial': data.get('fuente_oficial', ''),
                        'status': data.get('status', ''),
                        'fecha_publicacion': self.parse_fecha(data.get('Fecha de Publicación', '')),
                        'fecha_ultima_reforma': self.parse_fecha(data.get('Fecha de Última Reforma', '')),
                        'numero_paginas': data.get('numero_paginas', 0) or 0,
                        'es_escaneado': data.get('es_escaneado', False),
                        'tiene_tablas': data.get('tiene_tablas', False),
                        'url': data.get('url', ''),
                    }
                )

                if created:
                    materias = data.get('materia', [])
                    for nombre_materia in materias:
                        materia_obj, _ = Materia.objects.get_or_create(
                            nombre=nombre_materia.strip().lower()
                        )
                        doc.materias.add(materia_obj)
                    creados += 1

            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Error en {archivo}: {e}'))
                errores += 1

        self.stdout.write(self.style.SUCCESS(
            f'Importacion completada: {creados} creados, {errores} errores'
        ))
