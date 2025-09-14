from django.shortcuts import render, get_object_or_404, redirect
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm

def post_list(request):
    posts = Post.objects.all().order_by('-id')  # últimos posts primero
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request, 'blog/post_detail.html', {'post': post})

def autor_form(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = AutorForm()
    return render(request, 'blog/autor_form.html', {'form': form})

def categoria_form(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = CategoriaForm()
    return render(request, 'blog/categoria_form.html', {'form': form})

def post_form(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form})

def buscar_post(request):
    query = request.GET.get('q', '')
    posts = Post.objects.filter(titulo__icontains=query)
    return render(request, 'blog/post_list.html', {'posts': posts, 'query': query})
