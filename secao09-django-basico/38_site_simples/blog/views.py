"""Views do blog."""

from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render

from .data import posts


def index(request: HttpRequest) -> HttpResponse:
    """Lista de posts."""
    return render(request, 'blog/index.html', {'titulo': 'Blog', 'posts': posts})


def post(request: HttpRequest, post_id: int) -> HttpResponse:
    """Página de um post."""
    encontrado = next((item for item in posts if item['id'] == post_id), None)
    if encontrado is None:
        raise Http404('Post não existe.')
    contexto = {'titulo': encontrado['titulo'], 'post': encontrado}
    return render(request, 'blog/post.html', contexto)
