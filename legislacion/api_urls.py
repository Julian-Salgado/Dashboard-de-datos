from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from .api_views import DocumentoViewSet, MateriaViewSet, EstadisticasView


router = DefaultRouter()
router.register(r'documentos', DocumentoViewSet)
router.register(r'materias', MateriaViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('estadisticas/', EstadisticasView.as_view(), name='estadisticas'),
    path('token/', obtain_auth_token, name='api-token'),
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]