from django.shortcuts import render, get_object_or_404
from django.db.models import Count, Q
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from .models import Documento, Materia


def home(request):
    total_docs = Documento.objects.count()
    total_materias = Materia.objects.count()

    por_jurisdiccion = (
        Documento.objects.values('jurisdiccion')
        .annotate(total=Count('id'))
        .order_by('-total')
    )

    por_status = (
        Documento.objects.values('status')
        .annotate(total=Count('id'))
        .order_by('-total')
    )

    context = {
        'total_docs': total_docs,
        'total_materias': total_materias,
        'por_jurisdiccion': por_jurisdiccion,
        'por_status': por_status,
    }

    return render(request, 'legislacion/home.html', context)


def lista_documentos(request):
    documentos = Documento.objects.all()

    # Búsqueda
    query = request.GET.get('q', '')
    if query:
        documentos = documentos.filter(
            Q(titulo__icontains=query) |
            Q(contenido__icontains=query)
        )

    # Filtro por jurisdicción
    jurisdiccion = request.GET.get('jurisdiccion', '')
    if jurisdiccion:
        documentos = documentos.filter(jurisdiccion=jurisdiccion)

    # Filtro por status
    status = request.GET.get('status', '')
    if status:
        documentos = documentos.filter(status=status)

    # Filtro por materia
    materia = request.GET.get('materia', '')
    if materia:
        documentos = documentos.filter(materias__nombre=materia)

    documentos = documentos.order_by('-fecha_publicacion')

    # Paginación
    paginator = Paginator(documentos, 20)
    page = request.GET.get('page')
    documentos = paginator.get_page(page)

    # Opciones para los filtros
    jurisdicciones = Documento.objects.values_list('jurisdiccion', flat=True).distinct()
    statuses = Documento.objects.values_list('status', flat=True).distinct()
    materias = Materia.objects.all()

    context = {
        'documentos': documentos,
        'query': query,
        'jurisdiccion': jurisdiccion,
        'status': status,
        'materia': materia,
        'jurisdicciones': jurisdicciones,
        'statuses': statuses,
        'materias': materias,
    }

    return render(request, 'legislacion/lista.html', context)


@login_required
def detalle_documento(request, pk):
    documento = get_object_or_404(Documento, pk=pk)
    return render(request, 'legislacion/detalle.html', {'documento': documento})


def estadisticas(request):
    por_jurisdiccion = list(
        Documento.objects.values('jurisdiccion')
        .annotate(total=Count('id'))
        .order_by('-total')
    )

    por_materia = list(
        Materia.objects.annotate(total=Count('documentos'))
        .values('nombre', 'total')
        .order_by('-total')[:10]
    )

    por_status = list(
        Documento.objects.values('status')
        .annotate(total=Count('id'))
        .order_by('-total')
    )

    context = {
        'por_jurisdiccion': por_jurisdiccion,
        'por_materia': por_materia,
        'por_status': por_status,
    }

    return render(request, 'legislacion/estadisticas.html', context)