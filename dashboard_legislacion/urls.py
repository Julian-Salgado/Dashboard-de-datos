from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from accounts.views import registro

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('legislacion.urls')),
    path('api/', include('legislacion.api_urls')),
    path('login/', auth_views.LoginView.as_view(
        template_name='registration/login.html'
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/', registro, name='registro'),
]