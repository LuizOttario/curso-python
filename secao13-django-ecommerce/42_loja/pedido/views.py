"""Carrinho, compra e pedidos."""

from typing import Any

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import DetailView, ListView
from perfil.models import PerfilUsuario
from produto.models import Variacao

from . import carrinho
from .models import ItemPedido, Pedido


def ver_carrinho(request: HttpRequest) -> HttpResponse:
    """Página do carrinho."""
    contexto = {'itens': carrinho.obter_itens(request), 'titulo': 'Carrinho'}
    return render(request, 'pedido/carrinho.html', contexto)


@require_POST
def adicionar(request: HttpRequest) -> HttpResponse:
    """Adiciona uma unidade ao carrinho, respeitando o estoque."""
    variacao_id = request.POST.get('variacao', '')
    if not variacao_id.isdecimal():
        messages.error(request, 'Escolha uma opção do produto.')
        return redirect('produto:lista')

    variacao = get_object_or_404(
        Variacao.objects.select_related('produto'), pk=variacao_id
    )
    quantidade = carrinho.obter_quantidades(request).get(str(variacao.pk), 0) + 1
    if quantidade > variacao.estoque:
        messages.error(
            request, f'Estoque insuficiente: {variacao.estoque} unidade(s) de '
            f'"{variacao.produto}".'
        )
        return redirect(variacao.produto)

    carrinho.definir_quantidade(request, variacao.pk, quantidade)
    messages.success(request, f'"{variacao.produto}" adicionado ao carrinho.')
    return redirect(variacao.produto)


@require_POST
def remover(request: HttpRequest, variacao_id: int) -> HttpResponse:
    """Remove um item do carrinho."""
    carrinho.definir_quantidade(request, variacao_id, 0)
    messages.success(request, 'Item removido.')
    return redirect('pedido:carrinho')


def _ajustar_ao_estoque(request: HttpRequest, itens: list[carrinho.Item]) -> bool:
    """Reduz as quantidades que passam do estoque e avisa o usuário."""
    ajustou = False
    for item in itens:
        estoque = item.variacao.estoque
        if item.quantidade > estoque:
            ajustou = True
            carrinho.definir_quantidade(request, item.variacao.pk, estoque)
            messages.warning(
                request,
                f'"{item.variacao.produto}" agora tem {estoque} unidade(s) em '
                'estoque. Ajustamos o seu carrinho.',
            )
    return ajustou


@login_required
def resumo(request: HttpRequest) -> HttpResponse:
    """Confirmação dos dados antes de fechar o pedido."""
    itens = carrinho.obter_itens(request)
    if not itens:
        messages.error(request, 'Seu carrinho está vazio.')
        return redirect('produto:lista')
    perfil = PerfilUsuario.objects.filter(usuario=request.user).first()
    if perfil is None:
        messages.error(request, 'Complete seus dados para continuar.')
        return redirect('perfil:dados')
    contexto = {'itens': itens, 'perfil': perfil, 'titulo': 'Resumo da compra'}
    return render(request, 'pedido/resumo.html', contexto)


@login_required
@require_POST
@transaction.atomic
def salvar(request: HttpRequest) -> HttpResponse:
    """Confere o estoque, cria o pedido e limpa o carrinho."""
    if not PerfilUsuario.objects.filter(usuario=request.user).exists():
        messages.error(request, 'Complete seus dados para continuar.')
        return redirect('perfil:dados')

    itens = carrinho.obter_itens(request, bloquear=True)
    if not itens:
        messages.error(request, 'Seu carrinho está vazio.')
        return redirect('produto:lista')
    if _ajustar_ao_estoque(request, itens):
        return redirect('pedido:carrinho')

    pedido = Pedido.objects.create(
        usuario=request.user,
        total=sum(item.subtotal for item in itens),
        quantidade_total=sum(item.quantidade for item in itens),
    )
    for item in itens:
        variacao = item.variacao
        ItemPedido.objects.create(
            pedido=pedido,
            produto=variacao.produto.nome,
            produto_id=variacao.produto_id,
            variacao=variacao.nome,
            variacao_id=variacao.pk,
            preco=variacao.preco,
            preco_promocional=variacao.preco_promocional,
            quantidade=item.quantidade,
            imagem=variacao.produto.imagem.name,
        )
        # shortcut: pedido não pago segura o estoque; devolver ao cancelar.
        variacao.estoque -= item.quantidade
        variacao.save(update_fields=['estoque'])

    carrinho.limpar(request)
    return redirect('pedido:pagar', pk=pedido.pk)


@login_required
def pagar(request: HttpRequest, pk: int) -> HttpResponse:
    """Pagamento simulado: confirmar aprova o pedido."""
    pedido = get_object_or_404(Pedido, pk=pk, usuario=request.user)
    if pedido.status != Pedido.Status.CRIADO:
        return redirect('pedido:detalhe', pk=pk)
    if request.method == 'POST':
        pedido.status = Pedido.Status.APROVADO
        pedido.save(update_fields=['status'])
        messages.success(request, 'Pagamento aprovado.')
        return redirect('pedido:detalhe', pk=pk)
    contexto = {'pedido': pedido, 'titulo': f'Pagamento do {pedido}'}
    return render(request, 'pedido/pagar.html', contexto)


class PedidosDoUsuarioMixin(LoginRequiredMixin):
    """Cada usuário só vê os próprios pedidos."""

    def get_queryset(self) -> QuerySet[Pedido]:
        return Pedido.objects.filter(usuario=self.request.user).order_by('-id')


class ListaPedidos(PedidosDoUsuarioMixin, ListView):
    """Pedidos do usuário."""

    template_name = 'pedido/lista.html'
    paginate_by = 10
    extra_context = {'titulo': 'Meus pedidos'}


class DetalhePedido(PedidosDoUsuarioMixin, DetailView):
    """Um pedido do usuário."""

    template_name = 'pedido/detalhe.html'
    context_object_name = 'pedido'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        return super().get_context_data(titulo=str(self.object), **kwargs)
