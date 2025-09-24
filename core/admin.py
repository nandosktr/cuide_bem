from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Idoso, Anotacao


@admin.register(Idoso)
class IdosoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'idade', 'condicoes_medicas')
    search_fields = ('nome', 'condicoes_medicas')


@admin.register(Anotacao)
class AnotacaoAdmin(admin.ModelAdmin):
    list_display = ('idoso', 'tipo', 'data_hora')
    list_filter = ('tipo', 'data_hora')
    search_fields = ('observacoes',)
    date_hierarchy = 'data_hora'
