"""Testes do blog."""

import tempfile
from io import BytesIO

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image
from site_setup.models import MenuLink, SiteSetup

from .models import Category, Page, Post, Tag


def imagem_png(largura: int, altura: int) -> SimpleUploadedFile:
    """Cria um PNG em memória."""
    buffer = BytesIO()
    Image.new('RGB', (largura, altura)).save(buffer, 'PNG')
    return SimpleUploadedFile('imagem.png', buffer.getvalue(), 'image/png')


class TesteBlog(TestCase):
    """Testa as páginas do site."""

    def setUp(self) -> None:
        self.autor = User.objects.create_user('ana', first_name='Ana')
        self.categoria = Category.objects.create(name='Programação')
        self.tag = Tag.objects.create(name='Python')
        self.post = Post.objects.create(
            title='Olá, Mundo', excerpt='Começo', content='<p>Conteúdo</p>',
            is_published=True, created_by=self.autor, category=self.categoria,
        )
        self.post.tags.add(self.tag)
        self.rascunho = Post.objects.create(
            title='Rascunho', excerpt='x', content='x', created_by=self.autor,
            category=self.categoria,
        )

    def test_slug_automatico_e_unico(self) -> None:
        self.assertEqual(self.post.slug, 'ola-mundo')
        outro = Post.objects.create(title='Olá, Mundo', excerpt='x', content='x')
        self.assertEqual(outro.slug, 'ola-mundo-2')

    def test_listas_mostram_so_publicados(self) -> None:
        paginas = {
            reverse('blog:index'): 'Início',
            self.categoria.get_absolute_url(): 'Categoria Programação',
            self.tag.get_absolute_url(): 'Tag Python',
            reverse('blog:created_by', args=[self.autor.pk]): 'Posts de Ana',
            reverse('blog:search') + '?search=conte': 'Busca por &quot;conte&quot;',
        }
        for url, titulo in paginas.items():
            with self.subTest(url=url):
                resposta = self.client.get(url)
                self.assertContains(resposta, f'<title>{titulo} |')
                self.assertContains(resposta, 'Olá, Mundo')
                self.assertNotContains(resposta, 'Rascunho')

    def test_busca_vazia_volta_para_o_inicio(self) -> None:
        resposta = self.client.get(reverse('blog:search'), {'search': ' '})
        self.assertRedirects(resposta, reverse('blog:index'))

    def test_detalhe_e_404(self) -> None:
        self.assertContains(
            self.client.get(self.post.get_absolute_url()), '<p>Conteúdo</p>'
        )
        pagina = Page.objects.create(title='Sobre', content='x')
        urls = [
            self.rascunho.get_absolute_url(),
            pagina.get_absolute_url(),
            reverse('blog:category', args=['nao-existe']),
            reverse('blog:tag', args=['nao-existe']),
            reverse('blog:created_by', args=[999]),
        ]
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 404)

        pagina.is_published = True
        pagina.save()
        self.assertContains(self.client.get(pagina.get_absolute_url()), 'Sobre')

    def test_paginacao_mantem_a_busca(self) -> None:
        for numero in range(12):
            Post.objects.create(
                title=f'Lote {numero}', excerpt='x', content='x', is_published=True
            )
        resposta = self.client.get(reverse('blog:search'), {'search': 'lote'})
        self.assertContains(resposta, '?search=lote&amp;page=2')

    def test_capa_redimensionada(self) -> None:
        with (
            tempfile.TemporaryDirectory() as pasta,
            override_settings(MEDIA_ROOT=pasta),
        ):
            self.post.cover = imagem_png(1800, 900)
            self.post.save()
            with Image.open(self.post.cover.path) as imagem:
                self.assertEqual(imagem.size, (900, 450))


class TesteSiteSetup(TestCase):
    """Testa a configuração do site."""

    def test_configuracao_aparece_no_site(self) -> None:
        self.assertEqual(self.client.get('/').status_code, 200)
        setup = SiteSetup.objects.create(
            title='Meu blog', description='Minha descrição', show_footer=False
        )
        MenuLink.objects.create(text='Sobre', url_or_path='/x/', site_setup=setup)
        resposta = self.client.get('/')
        self.assertContains(resposta, 'Meu blog')
        self.assertContains(resposta, '<a href="/x/">Sobre</a>', html=True)
        self.assertNotContains(resposta, '<footer')

    def test_favicon_deve_ser_png(self) -> None:
        setup = SiteSetup(title='x', description='x')
        setup.favicon = SimpleUploadedFile('icone.jpg', b'x')
        with self.assertRaisesMessage(ValidationError, 'PNG'):
            setup.full_clean()

    def test_favicon_redimensionado(self) -> None:
        with (
            tempfile.TemporaryDirectory() as pasta,
            override_settings(MEDIA_ROOT=pasta),
        ):
            setup = SiteSetup.objects.create(
                title='x', description='x', favicon=imagem_png(128, 128)
            )
            with Image.open(setup.favicon.path) as imagem:
                self.assertEqual(imagem.width, 32)


class TesteAdmin(TestCase):
    """Testa o que foi personalizado no admin."""

    def setUp(self) -> None:
        self.admin = User.objects.create_superuser('admin', password='x')
        self.client.force_login(self.admin)

    def test_so_uma_configuracao(self) -> None:
        url = reverse('admin:site_setup_sitesetup_add')
        self.assertEqual(self.client.get(url).status_code, 200)
        SiteSetup.objects.create(title='x', description='x')
        self.assertEqual(self.client.get(url).status_code, 403)

    def test_post_registra_autor_e_link(self) -> None:
        dados = {
            'title': 'Novo', 'excerpt': 'x', 'content': 'x', 'is_published': 'on',
        }
        resposta = self.client.post(reverse('admin:blog_post_add'), dados)
        self.assertEqual(resposta.status_code, 302)
        post = Post.objects.get(slug='novo')
        self.assertEqual(post.created_by, self.admin)
        self.assertIsNone(post.updated_by)

        url = reverse('admin:blog_post_change', args=[post.pk])
        self.assertContains(self.client.get(url), 'Ver no site')
        self.client.post(url, {**dados, 'slug': post.slug})
        post.refresh_from_db()
        self.assertEqual(post.updated_by, self.admin)
