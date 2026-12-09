"""Testes da loja."""

import tempfile
from decimal import Decimal
from io import BytesIO

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse
from perfil.models import PerfilUsuario
from PIL import Image
from produto.models import Produto, Variacao
from utils.cpf import limpar_cpf
from utils.dinheiro import formatar_real

from .models import Pedido

SENHA = 'uma-senha-de-teste-123'
CADASTRO = {
    'first_name': 'Ana', 'last_name': 'Souza', 'username': 'ana',
    'email': 'ana@example.com', 'senha': SENHA, 'senha2': SENHA, 'idade': 30,
    'data_nascimento': '1996-01-01', 'cpf': '529.982.247-25',
    'endereco': 'Rua A', 'numero': '1', 'bairro': 'Centro', 'cep': '30000-000',
    'cidade': 'Belo Horizonte', 'estado': 'MG',
}


class TesteUtilidades(SimpleTestCase):
    """Testa funções sem banco."""

    def test_cpf(self) -> None:
        self.assertEqual(limpar_cpf('529.982.247-25'), '52998224725')
        for cpf in ('529.982.247-24', '111.111.111-11', '123', '', '5299822472a'):
            with self.subTest(cpf=cpf), self.assertRaises(ValidationError):
                limpar_cpf(cpf)

    def test_preco(self) -> None:
        self.assertEqual(formatar_real(Decimal('1234.5')), 'R$ 1.234,50')


class TesteLoja(TestCase):
    """Testa a loja como um cliente usaria."""

    def setUp(self) -> None:
        self.produto = Produto.objects.create(
            nome='Camiseta Básica', descricao_curta='algodão', descricao_longa='x',
            preco_marketing=60, preco_marketing_promocional=50,
        )
        self.variacao = Variacao.objects.create(
            produto=self.produto, nome='M', preco=60, preco_promocional=50, estoque=3
        )

    def adicionar(self, vezes: int = 1) -> None:
        for _ in range(vezes):
            self.client.post(
                reverse('pedido:adicionar'), {'variacao': self.variacao.pk}
            )

    def no_carrinho(self) -> int:
        return self.client.session.get('carrinho', {}).get(str(self.variacao.pk), 0)

    def cadastrar(self) -> None:
        self.client.post(reverse('perfil:dados'), CADASTRO)

    def test_lista_busca_e_detalhe(self) -> None:
        resposta = self.client.get('/')
        self.assertContains(resposta, '<s>R$ 60,00</s>')
        url = reverse('produto:busca')
        self.assertContains(self.client.get(url, {'termo': 'ALGOD'}), 'Camiseta')
        self.assertNotContains(self.client.get(url, {'termo': 'zzz'}), 'Camiseta')
        self.assertEqual(self.produto.slug, 'camiseta-basica')
        resposta = self.client.get(self.produto.get_absolute_url())
        self.assertContains(resposta, 'data-final="R$ 50,00"')

    def test_carrinho_respeita_o_estoque(self) -> None:
        self.adicionar(5)
        self.assertEqual(self.no_carrinho(), 3)
        resposta = self.client.get(reverse('pedido:carrinho'))
        self.assertContains(resposta, 'R$ 150,00')
        self.client.post(reverse('pedido:remover', args=[self.variacao.pk]))
        self.assertEqual(self.no_carrinho(), 0)

    def test_adicionar_invalido(self) -> None:
        url = reverse('pedido:adicionar')
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertEqual(self.client.post(url, {'variacao': '9'}).status_code, 404)
        self.assertEqual(self.client.post(url, {'variacao': 'x'}).status_code, 302)

    def test_compra_completa(self) -> None:
        self.adicionar(2)
        resumo = reverse('pedido:resumo')
        resposta = self.client.get(resumo)
        self.assertRedirects(resposta, f'{reverse("perfil:login")}?next={resumo}')

        self.cadastrar()
        self.assertEqual(self.no_carrinho(), 2)
        self.assertContains(self.client.get(resumo), 'Rua A, 1')

        self.client.post(reverse('pedido:salvar'))
        pedido = Pedido.objects.get()
        self.assertEqual(pedido.total, Decimal('100.00'))
        self.assertEqual(pedido.itens.get().quantidade, 2)
        self.assertEqual(self.no_carrinho(), 0)
        self.variacao.refresh_from_db()
        self.assertEqual(self.variacao.estoque, 1)

        self.client.post(reverse('pedido:pagar', args=[pedido.pk]))
        pedido.refresh_from_db()
        self.assertEqual(pedido.status, 'A')
        self.assertContains(self.client.get(reverse('pedido:lista')), 'Aprovado')

    def test_estoque_que_acabou_ajusta_o_carrinho(self) -> None:
        self.adicionar(3)
        self.cadastrar()
        Variacao.objects.update(estoque=1)
        resposta = self.client.post(reverse('pedido:salvar'), follow=True)
        self.assertContains(resposta, 'Ajustamos o seu carrinho')
        self.assertEqual(self.no_carrinho(), 1)
        self.assertFalse(Pedido.objects.exists())

    def test_carrinho_vazio_nao_vira_pedido(self) -> None:
        self.cadastrar()
        self.client.post(reverse('pedido:salvar'))
        self.assertFalse(Pedido.objects.exists())

    def test_usuario_sem_perfil_precisa_completar(self) -> None:
        self.client.force_login(User.objects.create_user('semperfil'))
        self.adicionar()
        resposta = self.client.get(reverse('pedido:resumo'))
        self.assertRedirects(resposta, reverse('perfil:dados'))
        self.client.post(reverse('pedido:salvar'))
        self.assertFalse(Pedido.objects.exists())

    def test_pedido_de_outro_usuario_e_404(self) -> None:
        dono = User.objects.create_user('dono')
        pedido = Pedido.objects.create(usuario=dono, total=1, quantidade_total=1)
        self.client.force_login(User.objects.create_user('intruso'))
        for nome in ('detalhe', 'pagar'):
            url = reverse(f'pedido:{nome}', args=[pedido.pk])
            self.assertEqual(self.client.get(url).status_code, 404)
        self.client.logout()
        url = reverse('pedido:detalhe', args=[pedido.pk])
        self.assertEqual(self.client.get(url).status_code, 302)

    def test_login_mantem_o_carrinho(self) -> None:
        User.objects.create_user('ze', password=SENHA)
        self.adicionar()
        login = {'username': 'ze', 'password': SENHA}
        resposta = self.client.post(reverse('perfil:login'), login)
        self.assertRedirects(resposta, '/')
        self.assertEqual(self.no_carrinho(), 1)

    def test_cpf_unico_e_senha_opcional_ao_atualizar(self) -> None:
        self.cadastrar()
        dados = {**CADASTRO, 'senha': '', 'senha2': '', 'cidade': 'Betim'}
        self.client.post(reverse('perfil:dados'), dados)
        perfil = PerfilUsuario.objects.get()
        self.assertEqual((perfil.cidade, perfil.cpf), ('Betim', '52998224725'))
        self.assertTrue(perfil.usuario.check_password(SENHA))

        self.client.logout()
        outro = {**CADASTRO, 'username': 'bia', 'email': 'bia@example.com'}
        outro['cpf'] = '52998224725'
        resposta = self.client.post(reverse('perfil:dados'), outro)
        self.assertIn('cpf', resposta.context['form_perfil'].errors)
        self.assertFalse(User.objects.filter(username='bia').exists())

    def test_senhas_invalidas(self) -> None:
        for senha, senha2 in (('', ''), ('123', '123'), (SENHA, 'outra')):
            with self.subTest(senha=senha):
                dados = {**CADASTRO, 'senha': senha, 'senha2': senha2}
                resposta = self.client.post(reverse('perfil:dados'), dados)
                self.assertEqual(resposta.status_code, 200)
        self.assertFalse(User.objects.exists())

    def test_imagem_redimensionada(self) -> None:
        buffer = BytesIO()
        Image.new('RGB', (1600, 800)).save(buffer, 'PNG')
        with (
            tempfile.TemporaryDirectory() as pasta,
            override_settings(MEDIA_ROOT=pasta),
        ):
            self.produto.imagem = SimpleUploadedFile('i.png', buffer.getvalue())
            self.produto.save()
            with Image.open(self.produto.imagem.path) as imagem:
                self.assertEqual(imagem.size, (800, 400))
