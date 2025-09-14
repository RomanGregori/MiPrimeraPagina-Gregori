from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('autor/', views.autor_form, name='autor_form'),
    path('categoria/', views.categoria_form, name='categoria_form'),
    path('post/', views.post_form, name='post_form'),
    path('buscar/', views.buscar_post, name='buscar_post'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('', views.post_list, name='post_list'),
]
