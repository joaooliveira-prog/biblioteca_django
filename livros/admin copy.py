# livros/admin.py
from django.contrib import admin
from .models import Livro
# @admin.register registra a classe no painel admin
@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    # Colunas exibidas na listagem
    list_display = ['titulo', 'ano_publicacao', 'disponivel']
    # Filtros laterais
    list_filter = ['disponivel', 'ano_publicacao']
    # Campos onde a busca funciona
    search_fields = ['titulo']
    # Ordenação padrão da listagem
    ordering = ['titulo']