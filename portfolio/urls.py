from django.urls import path
from .views import PostList

urlpatterns = [
  django_admin
    path('', PostList.as_view(), name='post_list'),
    path('post/<slug:slug>/', PostDetail.as_view(), name='post_detail')
    path('', PostList.as_view(), name='post_list')
 Setup
]