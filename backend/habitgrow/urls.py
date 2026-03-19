from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.contrib.auth import views as auth_views

# Importar tus vistas (incluyendo la que hicimos para el HTML)
from habitgrow.views import dashboard_view, DashboardViewSet,crear_habito_view, jardin_view
# ... tus otros imports

router = DefaultRouter()
# Registra solo lo que sea estrictamente API (JSON)
router.register(r'dashboard-api', DashboardViewSet, basename='dashboard-api')
# ... tus otros registros

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Vista HTML Principal (La que usa el template)
    path('dashboard/', dashboard_view, name='dashboard'),

    
    # Login
    path('', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    path('/crear-habito/', crear_habito_view, name='crear_habito'),
    path('jardin/', jardin_view, name='jardin'),
    
    # API v1 (El router ya incluye sus propios patrones, no necesita format_suffix)
    path('api/v1/', include(router.urls)),
    
    path('api-auth/', include('rest_framework.urls')),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    
    path('users/', include('users.urls')),
    path('logout/', auth_views.LogoutView.as_view(next_page='login.html'), name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)