"""Admin do blog."""

from typing import Any

from django.contrib import admin
from django.forms import ModelForm
from django.http import HttpRequest
from django.utils.html import format_html
from django_summernote.admin import SummernoteModelAdmin

from .models import Category, Page, Post, Tag


@admin.register(Tag, Category)
class NomeESlugAdmin(admin.ModelAdmin):
    """Admin de tags e categorias."""

    list_display = 'id', 'name', 'slug'
    list_display_links = ('name',)
    search_fields = 'name', 'slug'
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Page)
class PageAdmin(SummernoteModelAdmin):
    """Admin de páginas."""

    summernote_fields = ('content',)
    list_display = 'id', 'title', 'is_published'
    list_display_links = ('title',)
    list_editable = ('is_published',)
    search_fields = 'title', 'content'


@admin.register(Post)
class PostAdmin(SummernoteModelAdmin):
    """Admin de posts."""

    summernote_fields = ('content',)
    list_display = 'id', 'title', 'is_published', 'created_by'
    list_display_links = ('title',)
    list_editable = ('is_published',)
    list_filter = 'category', 'is_published'
    search_fields = 'title', 'excerpt', 'content'
    list_per_page = 50
    ordering = ('-id',)
    autocomplete_fields = 'tags', 'category'
    readonly_fields = (
        'created_at',
        'updated_at',
        'created_by',
        'updated_by',
        'link_no_site',
    )

    @admin.display(description='link')
    def link_no_site(self, post: Post) -> str:
        """Link para o post, se ele já puder ser visto."""
        if not post.pk or not post.is_published:
            return '-'
        return format_html(
            '<a href="{}" target="_blank">Ver no site</a>', post.get_absolute_url()
        )

    def save_model(
        self, request: HttpRequest, post: Post, form: ModelForm, change: bool
    ) -> None:
        """Registra quem criou e quem atualizou."""
        if change:
            post.updated_by = request.user
        else:
            post.created_by = request.user
        super().save_model(request, post, form, change)

    def get_form(self, request: HttpRequest, *args: Any, **kwargs: Any) -> Any:
        """Explica que o slug é opcional."""
        kwargs['help_texts'] = {'slug': 'Deixe vazio para gerar a partir do título.'}
        return super().get_form(request, *args, **kwargs)
