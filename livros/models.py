# livros/models.py
from django.db import models


class Autor(models.Model):
    nome = models.CharField(max_length=150)
    data_nascimento = models.DateField(blank=True, null=True)
    nacionalidade = models.CharField(max_length=100, blank=True)
    biografia = models.TextField(blank=True)

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        ordering = ['nome']


class Editora(models.Model):
    nome = models.CharField(max_length=150)
    cidade = models.CharField(max_length=100, blank=True)
    site = models.URLField(blank=True)

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Editora"
        verbose_name_plural = "Editoras"
        ordering = ['nome']


class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    # related_name='livros' -> autor.livros.all()
    autor = models.ForeignKey(
        Autor, on_delete=models.CASCADE, related_name='livros'
    )
    # SET_NULL: se a editora for apagada, o livro fica sem editora
    editora = models.ForeignKey(
        Editora, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='livros'
    )
    ano_publicacao = models.IntegerField(blank=True, null=True)
    disponivel = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo}"

    class Meta:
        verbose_name = "Livro"
        verbose_name_plural = "Livros"
        ordering = ['titulo']
