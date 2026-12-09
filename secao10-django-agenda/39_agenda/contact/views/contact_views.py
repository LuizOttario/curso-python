"""Listagem, busca e detalhe dos contatos."""

from django.core.paginator import Paginator
from django.db.models import Q, QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from contact.models import Contact

CONTATOS_POR_PAGINA = 10


def _renderizar_lista(
    request: HttpRequest, contatos: QuerySet[Contact], titulo: str
) -> HttpResponse:
    pagina = Paginator(contatos, CONTATOS_POR_PAGINA).get_page(request.GET.get('page'))
    contexto = {'page_obj': pagina, 'titulo': titulo}
    return render(request, 'contact/index.html', contexto)


def index(request: HttpRequest) -> HttpResponse:
    """Lista dos contatos, do mais novo para o mais antigo."""
    contatos = Contact.objects.filter(show=True).order_by('-id')
    return _renderizar_lista(request, contatos, 'Contatos')


def search(request: HttpRequest) -> HttpResponse:
    """Busca por nome, sobrenome, telefone e e-mail."""
    termo = request.GET.get('q', '').strip()
    if not termo:
        return redirect('contact:index')
    contatos = (
        Contact.objects.filter(show=True)
        .filter(
            Q(first_name__icontains=termo)
            | Q(last_name__icontains=termo)
            | Q(phone__icontains=termo)
            | Q(email__icontains=termo)
        )
        .order_by('-id')
    )
    return _renderizar_lista(request, contatos, f'Busca por "{termo}"')


def contact(request: HttpRequest, contact_id: int) -> HttpResponse:
    """Detalhe de um contato."""
    contato = get_object_or_404(
        Contact.objects.select_related('category', 'owner'), pk=contact_id, show=True
    )
    contexto = {'contact': contato, 'titulo': str(contato)}
    return render(request, 'contact/contact.html', contexto)
