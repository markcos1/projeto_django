from django.db import models
from django.utils.text import slugify

class Post(models.Model):

    STATUS_CHOICES = (
        ('rascunho', 'Rascunho'),
        ('publicado', 'Publicado'),
    )

    titulo = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    conteudo = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='rascunho')
    criado_em = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:  # Verifica se o objeto é novo (não possui ID)
            self.slug = slugify(self.titulo)  # Gera o slug a partir do título
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo


