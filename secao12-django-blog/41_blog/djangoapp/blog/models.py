"""Models do blog."""

from typing import Any

from django.conf import settings
from django.db import models
from django.urls import reverse
from utils.images import redimensionar_imagem
from utils.slugs import gerar_slug

LARGURA_CAPA = 900


class Tag(models.Model):
    """Assunto de um post."""

    name = models.CharField('nome', max_length=100)
    slug = models.SlugField(unique=True, blank=True, max_length=200)

    class Meta:
        verbose_name = 'tag'
        verbose_name_plural = 'tags'

    def __str__(self) -> str:
        return self.name

    def save(self, *args: Any, **kwargs: Any) -> None:
        """Gera o slug se estiver vazio."""
        self.slug = self.slug or gerar_slug(self, self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self) -> str:
        """Página com os posts da tag."""
        return reverse('blog:tag', args=[self.slug])


class Category(models.Model):
    """Categoria de um post."""

    name = models.CharField('nome', max_length=100)
    slug = models.SlugField(unique=True, blank=True, max_length=200)

    class Meta:
        verbose_name = 'categoria'
        verbose_name_plural = 'categorias'

    def __str__(self) -> str:
        return self.name

    def save(self, *args: Any, **kwargs: Any) -> None:
        """Gera o slug se estiver vazio."""
        self.slug = self.slug or gerar_slug(self, self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self) -> str:
        """Página com os posts da categoria."""
        return reverse('blog:category', args=[self.slug])


class Page(models.Model):
    """Página fixa, como "Sobre"."""

    title = models.CharField('título', max_length=65)
    slug = models.SlugField(unique=True, blank=True, max_length=200)
    is_published = models.BooleanField('publicada', default=False)
    content = models.TextField('conteúdo')

    class Meta:
        verbose_name = 'página'
        verbose_name_plural = 'páginas'

    def __str__(self) -> str:
        return self.title

    def save(self, *args: Any, **kwargs: Any) -> None:
        """Gera o slug se estiver vazio."""
        self.slug = self.slug or gerar_slug(self, self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self) -> str:
        """Endereço da página."""
        return reverse('blog:page', args=[self.slug])


class PostManager(models.Manager):
    """Consultas de posts."""

    def get_published(self) -> models.QuerySet['Post']:
        """Posts publicados, do mais novo para o mais antigo."""
        return (
            self.filter(is_published=True)
            .select_related('category', 'created_by')
            .prefetch_related('tags')
            .order_by('-pk')
        )


class Post(models.Model):
    """Post do blog."""

    objects = PostManager()

    title = models.CharField('título', max_length=65)
    slug = models.SlugField(unique=True, blank=True, max_length=200)
    excerpt = models.CharField('excerto', max_length=150)
    is_published = models.BooleanField('publicado', default=False)
    content = models.TextField('conteúdo')
    cover = models.ImageField('capa', upload_to='posts/%Y/%m/', blank=True)
    cover_in_post_content = models.BooleanField(
        'capa no conteúdo',
        default=True,
        help_text='Mostra a capa também dentro do post.',
    )
    created_at = models.DateTimeField('criado em', auto_now_add=True)
    updated_at = models.DateTimeField('atualizado em', auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name='criado por',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='posts_criados',
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name='atualizado por',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='posts_atualizados',
    )
    category = models.ForeignKey(
        Category,
        verbose_name='categoria',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )
    tags = models.ManyToManyField(Tag, blank=True)

    class Meta:
        verbose_name = 'post'
        verbose_name_plural = 'posts'

    def __str__(self) -> str:
        return self.title

    def save(self, *args: Any, **kwargs: Any) -> None:
        """Gera o slug e redimensiona a capa quando ela muda."""
        self.slug = self.slug or gerar_slug(self, self.title)
        nome_antes = self.cover.name
        super().save(*args, **kwargs)
        # Ao salvar um upload novo, o nome ganha a pasta do upload_to.
        if self.cover and self.cover.name != nome_antes:
            redimensionar_imagem(self.cover, LARGURA_CAPA)

    def get_absolute_url(self) -> str:
        """Endereço do post."""
        return reverse('blog:post', args=[self.slug])
