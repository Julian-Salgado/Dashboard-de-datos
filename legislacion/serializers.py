from rest_framework import serializers
from .models import Materia, Documento


class MateriaSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Materia."""

    class Meta:
        model = Materia
        fields = ['id', 'nombre']


class DocumentoListSerializer(serializers.ModelSerializer):
    """
    Versión resumida del documento (para listados).
    No incluye el contenido completo para no hacer la respuesta pesada.
    """
    materias = MateriaSerializer(many=True, read_only=True)

    class Meta:
        model = Documento
        exclude = ['contenido']


class DocumentoDetailSerializer(serializers.ModelSerializer):
    """Versión completa del documento (para el detalle)."""
    materias = MateriaSerializer(many=True, read_only=True)

    class Meta:
        model = Documento
        fields = '__all__'


class EstadisticasSerializer(serializers.Serializer):
    """Serializer para las estadísticas generales."""
    total_documentos = serializers.IntegerField()
    por_jurisdiccion = serializers.ListField()
    por_status = serializers.ListField()
    por_materia = serializers.ListField()