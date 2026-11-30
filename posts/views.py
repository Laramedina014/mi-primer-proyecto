from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q



def inicio(request):
    return render(request, "posts/inicio.html")

def acerca(request):
    return render(request, "posts/acerca.html")

def contacto(request):
    return render(request, "posts/contacto.html")


def lista_posts(request):
    busqueda= request.GET.get("q", "").strip()
    lista = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    if busqueda:
        lista= lista.filter(
            Q(titulo__icontains=busqueda) |
            Q(contenido__icontains=busqueda)
        
        )


    paginator = Paginator(lista, 4)  # Muestra 4 posts por página
    pagina = request.GET.get("page")
    posts = paginator.get_page(pagina)
    return render(request, "posts/lista_posts.html", {
        "posts": posts,
        "busqueda": busqueda, 
    })

@login_required
def crear_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.save()
            messages.success(request, "¡El post fue creado correctamente!")
            return redirect("lista_posts")
        else:
            messages.error(request, "Por favor corregí los errores en el formulario.")
    else:
        form = PostForm()
    return render(request, "posts/post_form.html", {
        "form": form,
        "titulo_pagina": "Crear post",
        "texto_boton": "Crear"
    })

def detalle_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "posts/detalle_posts.html", {
        "post": post
    })

@login_required
def editar_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if post.autor != request.user:
        messages.error(request, "No tenés permiso para editar este post.")
        return redirect("detalle_post", slug=post.slug)
    
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Los cambios se guardaron correctamente!")
            return redirect("detalle_post", slug=post.slug)
        else:
            messages.error(request, "Por favor corregí los errores en el formulario.")
    else:
        form = PostForm(instance=post)
    return render(request, "posts/post_form.html", {
        "form": form,
        "post": post,
        "titulo_pagina": "Editar post",
        "texto_boton": "Guardar cambios"
    })

@login_required
def eliminar_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    if post.autor != request.user:
        messages.error(request, "No tenés permiso para eliminar este post.")
        return redirect("lista_posts")

    if request.method == "POST":
        post.delete()
        messages.success(request, "La publicación fue eliminada correctamente.")
        return redirect("lista_posts")

    return render(request, "posts/post_confirm_delete.html", {
        "post": post
    })

def registro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Tu cuenta fue creada con éxito! Ya podés iniciar sesión.")
            return redirect("inicio")
        else:
            messages.error(request, "Hubo un error al registrar la cuenta. Revisá los campos.")
    else:
        form = UserCreationForm()
    return render(request, "accounts/registro.html", {"form": form})
