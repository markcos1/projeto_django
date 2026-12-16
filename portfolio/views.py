from django.views.generic import ListView, DetailView
from .models import Post

class PostList(ListView): 
    queryset = Post.objects.filter(status='publicado').order_by('-criado_em')
    template_name = 'portfolio/post_list.html'
    context_object_name = 'posts'

class PostDetail(DetailView): 
    queryset = Post.objects.filter(status='publicado')
    template_name = 'portfolio/post_detail.html'
    context_object_name = 'post'    