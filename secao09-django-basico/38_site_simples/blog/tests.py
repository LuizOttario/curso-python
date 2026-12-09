"""Testes das páginas do site."""

from django.test import SimpleTestCase
from django.urls import reverse

from .data import posts


class TestePaginas(SimpleTestCase):
    """Confere se as páginas respondem."""

    def test_inicio_e_blog(self) -> None:
        self.assertContains(self.client.get(reverse('home:index')), 'Bem-vindo')
        resposta = self.client.get(reverse('blog:index'))
        for post in posts:
            self.assertContains(resposta, post['titulo'])

    def test_post(self) -> None:
        resposta = self.client.get('/blog/post/1/')
        self.assertContains(resposta, posts[0]['texto'])

    def test_post_inexistente(self) -> None:
        self.assertEqual(self.client.get('/blog/post/999/').status_code, 404)
