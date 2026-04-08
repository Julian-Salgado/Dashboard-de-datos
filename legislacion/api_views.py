from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Count

from .models import Documento, Materia
from .serializers import (
    DocumentoListSerializer,
    DocumentoDetailSerializer,
    MateriaSerializer,
    EstadisticasSerializer,
)


class DocumentoViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para documentos de legislación.
    - GET /api/documentos/              → lista paginada
    - GET /api/documentos/{id}/         → detalle de un documento
    - GET /api/documentos/{id}/contenido/ → contenido completo (protegido)
    """
    queryset = Documento.objects.prefetch_related('materias').all()

    def get_serializer_class(self):
        if self.action == 'list':
            return DocumentoListSerializer
        return DocumentoDetailSerializer

    # ---------- Filtros y búsqueda ----------
    def get_queryset(self):
        qs = super().get_queryset()
        params = self.request.query_params

        # Búsqueda por título
        busqueda = params.get('busqueda')
        if busqueda:
            qs = qs.filter(titulo__icontains=busqueda)

        # Filtro por jurisdicción
        jurisdiccion = params.get('jurisdiccion')
        if jurisdiccion:
            qs = qs.filter(jurisdiccion__iexact=jurisdiccion)

        # Filtro por status
        status = params.get('status')
        if status:
            qs = qs.filter(status__iexact=status)

        # Filtro por materia
        materia = params.get('materia')
        if materia:
            qs = qs.filter(materias__nombre__icontains=materia)

        return qs

    # ---------- Endpoint protegido ----------
    @action(
        detail=True,
        methods=['get'],
        permission_classes=[permissions.IsAuthenticated]
    )
    def contenido(self, request, pk=None):
        """Devuelve el contenido completo de un documento. Requiere token."""
        documento = self.get_object()
        return Response({
            'id': documento.id,
            'titulo': documento.titulo,
            'contenido': documento.contenido,
        })


class MateriaViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para materias.
    - GET /api/materias/ → lista de todas las materias
    """
    queryset = Materia.objects.all()
    serializer_class = MateriaSerializer


class EstadisticasView(APIView):
    """
    Vista de estadísticas generales.
    - GET /api/estadisticas/ → datos agrupados
    """
    def get(self, request):
        data = {
            'total_documentos': Documento.objects.count(),
            'por_jurisdiccion': list(
                Documento.objects.values('jurisdiccion')
                .annotate(total=Count('id'))
                .order_by('-total')
            ),
            'por_status': list(
                Documento.objects.values('status')
                .annotate(total=Count('id'))
                .order_by('-total')
            ),
            'por_materia': list(
                Materia.objects.annotate(total=Count('documentos'))
                .values('nombre', 'total')
                .order_by('-total')
            ),
        }

        serializer = EstadisticasSerializer(data)
        return Response(serializer.data)