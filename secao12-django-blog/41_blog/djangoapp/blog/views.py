"""Views do blog, baseadas em classes."""

from typing import Any

from django.contrib.auth import get_user_model
from django.db.models import Q, QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import DetailView, ListView

from .models import Category, Page, Post, Tag


class PostListView(ListView):
    """Todos os posts publicados; base das outras listas."""

    template_name = 'blog/pages/index.html'
    paginate_by = 9
    page_title = 'Início'

    def get_queryset(self) -> QuerySet[Post]:
        return Post.objects.get_published()

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        return super().get_context_data(page_title=self.page_title, **kwargs)


class CreatedByListView(PostListView):
    """Posts de um autor."""

    def get_queryset(self) -> QuerySet[Post]:
        autor = get_object_or_404(get_user_model(), pk=self.kwargs['author_id'])
        self.page_title = f'Posts de {autor.get_full_name() or autor.username}'
        return super().get_queryset().filter(created_by=autor)


class CategoryListView(PostListView):
    """Posts de uma categoria."""

    def get_queryset(self) -> QuerySet[Post]:
        categoria = get_object_or_404(Category, slug=self.kwargs['slug'])
        self.page_title = f'Categoria {categoria.name}'
        return super().get_queryset().filter(category=categoria)


class TagListView(PostListView):
    """Posts de uma tag."""

    def get_queryset(self) -> QuerySet[Post]:
        tag = get_object_or_404(Tag, slug=self.kwargs['slug'])
        self.page_title = f'Tag {tag.name}'
        return super().get_queryset().filter(tags=tag)


class SearchListView(PostListView):
    """Busca no título, excerto e conteúdo."""

    def get(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        self.termo = request.GET.get('search', '').strip()
        if not self.termo:
            return redirect('blog:index')
        return super().get(request, *args, **kwargs)

    def get_queryset(self) -> QuerySet[Post]:
        self.page_title = f'Busca por "{self.termo[:30]}"'
        return super().get_queryset().filter(
            Q(title__icontains=self.termo)
            | Q(excerpt__icontains=self.termo)
            | Q(content__icontains=self.termo)
        )


class TituloDoObjetoMixin:
    """Usa o título do objeto como título da página."""

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        return super().get_context_data(page_title=self.object.title, **kwargs)


class PostDetailView(TituloDoObjetoMixin, DetailView):
    """Um post publicado."""

    template_name = 'blog/pages/post.html'
    context_object_name = 'post'

    def get_queryset(self) -> QuerySet[Post]:
        return Post.objects.get_published()


class PageDetailView(TituloDoObjetoMixin, DetailView):
    """Uma página publicada."""

    template_name = 'blog/pages/page.html'
    context_object_name = 'page'

    def get_queryset(self) -> QuerySet[Page]:
        return Page.objects.filter(is_published=True)
