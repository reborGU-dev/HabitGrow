from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Profile

# 1. Definimos el Recurso para Profile
class ProfileResource(resources.ModelResource):
    class Meta:
        model = Profile

# 2. Modificamos TU ProfileAdmin para que herede de ImportExport
@admin.register(Profile)
class ProfileAdmin(ImportExportModelAdmin): # <--- Aquí está la magia
    resource_class = ProfileResource # Conectamos el recurso
    
    """
    Configuración del admin para Profile.
    """
    list_display = ('user', 'nivel', 'total_xp', 'fecha_creacion')
    list_filter = ('nivel', 'fecha_creacion')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')
    
    fieldsets = (
        ('Usuario', {
            'fields': ('user',)
        }),
        ('Progreso', {
            'fields': ('total_xp', 'nivel')
        }),
        ('Personalización', {
            'fields': ('accesorios_equipados',)
        }),
        ('Información del Sistema', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )