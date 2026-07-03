# livros/admin.py
from django.contrib import admin
from .models import Livro, Autor, Editora


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'nacionalidade', 'data_nascimento']
    list_filter = ['nacionalidade']
    search_fields = ['nome']
    ordering = ['nome']


@admin.register(Editora)
class EditoraAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cidade']
    list_filter = ['cidade']
    search_fields = ['nome']
    ordering = ['nome']


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'editora', 'ano_publicacao', 'disponivel']
    list_filter = ['disponivel', 'ano_publicacao', 'editora']
    search_fields = ['titulo', 'autor__nome']
    ordering = ['titulo']
