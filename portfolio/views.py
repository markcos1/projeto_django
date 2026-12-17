from django.http import HttpResponse
from django.views import View

django_admin
class PostList(ListView): 
    queryset = Post.objects.filter(status='publicado').order_by('-criado_em')
    template_name = 'portfolio/post_list.html'
    context_object_name = 'posts'

class PostDetail(DetailView): 
    queryset = Post.objects.filter(status='publicado')
    template_name = 'portfolio/post_detail.html'
    context_object_name = 'post'    

class PostList(View):
    def get(self, request):
        return HttpResponse("Hello World!")
 Setup
