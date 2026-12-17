from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'slug', 'status', 'criado_em')
    prepopulated_fields = {'slug': ('titulo',)}
    list_filter = ('status', 'criado_em')
    search_fields = ('titulo', 'conteudo')
