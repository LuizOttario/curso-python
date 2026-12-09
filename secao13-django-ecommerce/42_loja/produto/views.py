"""Lista, busca e detalhe de produtos."""

from typing import Any

from django.db.models import Q, QuerySet
from django.views.generic import DetailView, ListView

from .models import Produto


class ListaProdutos(ListView):
    """Produtos do mais novo para o mais antigo."""

    model = Produto
    template_name = 'produto/lista.html'
    paginate_by = 9
    ordering = ('-id',)
    extra_context = {'titulo': 'Produtos'}


class Busca(ListaProdutos):
    """Busca por nome e descrição."""

    def get_queryset(self) -> QuerySet[Produto]:
        termo = self.request.GET.get('termo', '').strip()
        return super().get_queryset().filter(
            Q(nome__icontains=termo)
            | Q(descricao_curta__icontains=termo)
            | Q(descricao_longa__icontains=termo)
        )

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        termo = self.request.GET.get('termo', '').strip()
        return super().get_context_data(**kwargs) | {'titulo': f'Busca por "{termo}"'}


class DetalheProduto(DetailView):
    """Página de um produto."""

    queryset = Produto.objects.prefetch_related('variacoes')
    template_name = 'produto/detalhe.html'
    context_object_name = 'produto'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        return super().get_context_data(titulo=self.object.nome, **kwargs)
