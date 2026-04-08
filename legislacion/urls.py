from django.urls import path
from . import views

app_name = 'legislacion'

urlpatterns = [
    path('', views.home, name='home'),
    path('documentos/', views.lista_documentos, name='lista'),
    path('documentos/<int:pk>/', views.detalle_documento, name='detalle'),
    path('estadisticas/', views.estadisticas, name='estadisticas'),
]