"""Testes da agenda."""

import tempfile
from io import BytesIO

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Contact

SENHA = 'uma-senha-de-teste-123'


class TesteAgenda(TestCase):
    """Percorre as páginas como visitante, dono e outro usuário."""

    def setUp(self) -> None:
        self.dono = User.objects.create_user(
            'dono', 'dono@example.com', SENHA, first_name='Dono', last_name='Silva'
        )
        self.outro = User.objects.create_user('outro', 'outro@example.com', SENHA)
        self.contato = Contact.objects.create(
            first_name='Ana', last_name='Souza', phone='3199', owner=self.dono
        )
        self.oculto = Contact.objects.create(
            first_name='Oculto', phone='1', show=False, owner=self.dono
        )

    def url(self, nome: str) -> str:
        return reverse(f'contact:{nome}', args=[self.contato.pk])

    def test_lista_esconde_contatos_ocultos(self) -> None:
        resposta = self.client.get(reverse('contact:index'))
        self.assertContains(resposta, 'Ana Souza')
        self.assertNotContains(resposta, 'Oculto')
        url = reverse('contact:contact', args=[self.oculto.pk])
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_busca_com_paginacao_mantem_o_termo(self) -> None:
        for numero in range(12):
            Contact.objects.create(first_name='Bia', phone=str(numero))
        resposta = self.client.get(reverse('contact:search'), {'q': 'bia', 'page': 2})
        self.assertEqual(len(resposta.context['page_obj']), 2)
        self.assertContains(resposta, '?q=bia&amp;page=1')
        resposta = self.client.get(reverse('contact:search'), {'q': ''})
        self.assertRedirects(resposta, reverse('contact:index'))

    def test_visitante_precisa_entrar(self) -> None:
        for url in (reverse('contact:create'), self.url('update'), self.url('delete')):
            resposta = self.client.get(url)
            self.assertRedirects(resposta, f'{reverse("contact:login")}?next={url}')

    def test_so_o_dono_edita_e_apaga(self) -> None:
        self.client.force_login(self.outro)
        self.assertNotContains(self.client.get(self.url('contact')), 'Editar')
        for nome in ('update', 'delete'):
            self.assertEqual(self.client.post(self.url(nome)).status_code, 404)
        self.assertTrue(Contact.objects.filter(pk=self.contato.pk).exists())

        self.client.force_login(self.dono)
        self.assertContains(self.client.get(self.url('contact')), 'Editar')
        self.client.get(self.url('delete'))
        self.assertTrue(Contact.objects.filter(pk=self.contato.pk).exists())
        self.client.post(self.url('delete'))
        self.assertFalse(Contact.objects.filter(pk=self.contato.pk).exists())

    def test_criar_com_foto_e_validar(self) -> None:
        self.client.force_login(self.dono)
        dados = {'first_name': 'Rui', 'last_name': 'Rui', 'phone': '1'}
        resposta = self.client.post(reverse('contact:create'), dados)
        self.assertContains(resposta, 'não pode ser igual')

        buffer = BytesIO()
        Image.new('RGB', (2, 2)).save(buffer, 'PNG')
        dados['last_name'] = 'Costa'
        with (
            tempfile.TemporaryDirectory() as pasta,
            override_settings(MEDIA_ROOT=pasta),
        ):
            foto = SimpleUploadedFile('foto.png', buffer.getvalue(), 'image/png')
            self.client.post(reverse('contact:create'), {**dados, 'picture': foto})
            contato = Contact.objects.get(first_name='Rui')
            self.assertEqual(contato.owner, self.dono)
            self.assertTrue(contato.picture.name.startswith('pictures/'))

            url = reverse('contact:update', args=[contato.pk])
            self.client.post(url, {**dados, 'phone': '2'})
            contato.refresh_from_db()
            self.assertEqual(contato.phone, '2')

    def test_cadastro_login_e_logout(self) -> None:
        dados = {
            'first_name': 'Nova', 'last_name': 'Pessoa', 'username': 'nova',
            'email': 'DONO@example.com', 'password1': SENHA, 'password2': SENHA,
        }
        url = reverse('contact:register')
        self.assertContains(self.client.post(url, dados), 'Já existe um usuário')
        dados['email'] = 'nova@example.com'
        self.assertRedirects(self.client.post(url, dados), reverse('contact:login'))

        login = {'username': 'nova', 'password': SENHA}
        externo = f'{reverse("contact:login")}?next=https://malicioso.example/'
        resposta = self.client.post(externo, login)
        self.assertRedirects(resposta, reverse('contact:index'))
        self.assertEqual(self.client.get(reverse('contact:logout')).status_code, 405)
        self.client.post(reverse('contact:logout'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_atualizar_dados_com_senha_opcional(self) -> None:
        self.client.force_login(self.dono)
        url = reverse('contact:user_update')
        dados = {
            'first_name': 'Novo', 'last_name': 'Nome', 'username': 'dono',
            'email': 'dono@example.com',
        }
        self.assertRedirects(self.client.post(url, dados), url)
        self.dono.refresh_from_db()
        self.assertEqual(self.dono.first_name, 'Novo')
        self.assertTrue(self.dono.check_password(SENHA))

        senhas = {'password1': 'outra-senha-456', 'password2': 'diferente'}
        resposta = self.client.post(url, {**dados, **senhas})
        self.assertContains(resposta, 'não são iguais')
        senhas['password2'] = senhas['password1']
        self.assertRedirects(self.client.post(url, {**dados, **senhas}), url)
        self.dono.refresh_from_db()
        self.assertTrue(self.dono.check_password('outra-senha-456'))
