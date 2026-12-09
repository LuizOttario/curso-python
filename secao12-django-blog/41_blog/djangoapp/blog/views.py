"""Views do blog, em versão de funções."""

from django.contrib.auth import get_user_model
from django.core.paginator import Paginator
from django.db.models import Q, QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .models import Category, Page, Post, Tag

POSTS_POR_PAGINA = 9


def _renderizar_posts(
    request: HttpRequest, posts: QuerySet[Post], titulo: str
) -> HttpResponse:
    pagina = Paginator(posts, POSTS_POR_PAGINA).get_page(request.GET.get('page'))
    contexto = {'page_obj': pagina, 'page_title': titulo}
    return render(request, 'blog/pages/index.html', contexto)


def index(request: HttpRequest) -> HttpResponse:
    """Todos os posts publicados."""
    return _renderizar_posts(request, Post.objects.get_published(), 'Início')


def created_by(request: HttpRequest, author_id: int) -> HttpResponse:
    """Posts de um autor."""
    autor = get_object_or_404(get_user_model(), pk=author_id)
    posts = Post.objects.get_published().filter(created_by=autor)
    nome = autor.get_full_name() or autor.username
    return _renderizar_posts(request, posts, f'Posts de {nome}')


def category(request: HttpRequest, slug: str) -> HttpResponse:
    """Posts de uma categoria."""
    categoria = get_object_or_404(Category, slug=slug)
    posts = Post.objects.get_published().filter(category=categoria)
    return _renderizar_posts(request, posts, f'Categoria {categoria.name}')


def tag(request: HttpRequest, slug: str) -> HttpResponse:
    """Posts de uma tag."""
    etiqueta = get_object_or_404(Tag, slug=slug)
    posts = Post.objects.get_published().filter(tags=etiqueta)
    return _renderizar_posts(request, posts, f'Tag {etiqueta.name}')


def search(request: HttpRequest) -> HttpResponse:
    """Busca no título, excerto e conteúdo."""
    termo = request.GET.get('search', '').strip()
    if not termo:
        return redirect('blog:index')
    posts = Post.objects.get_published().filter(
        Q(title__icontains=termo)
        | Q(excerpt__icontains=termo)
        | Q(content__icontains=termo)
    )
    return _renderizar_posts(request, posts, f'Busca por "{termo[:30]}"')


def post(request: HttpRequest, slug: str) -> HttpResponse:
    """Um post publicado."""
    encontrado = get_object_or_404(Post.objects.get_published(), slug=slug)
    contexto = {'post': encontrado, 'page_title': encontrado.title}
    return render(request, 'blog/pages/post.html', contexto)


def page(request: HttpRequest, slug: str) -> HttpResponse:
    """Uma página publicada."""
    encontrada = get_object_or_404(Page, slug=slug, is_published=True)
    contexto = {'page': encontrada, 'page_title': encontrada.title}
    return render(request, 'blog/pages/page.html', contexto)
