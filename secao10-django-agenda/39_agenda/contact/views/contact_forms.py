"""Criação, edição e exclusão de contatos."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from contact.forms import ContactForm
from contact.models import Contact


@login_required
def create(request: HttpRequest) -> HttpResponse:
    """Cria um contato do usuário logado."""
    form = ContactForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        contato = form.save(commit=False)
        contato.owner = request.user
        contato.save()
        messages.success(request, 'Contato criado.')
        return redirect('contact:contact', contact_id=contato.pk)
    contexto = {'form': form, 'titulo': 'Novo contato'}
    return render(request, 'contact/form.html', contexto)


@login_required
def update(request: HttpRequest, contact_id: int) -> HttpResponse:
    """Atualiza um contato; só o dono pode."""
    contato = get_object_or_404(Contact, pk=contact_id, show=True, owner=request.user)
    form = ContactForm(request.POST or None, request.FILES or None, instance=contato)
    if form.is_valid():
        form.save()
        messages.success(request, 'Contato atualizado.')
        return redirect('contact:contact', contact_id=contato.pk)
    contexto = {'form': form, 'titulo': 'Editar contato'}
    return render(request, 'contact/form.html', contexto)


@login_required
def delete(request: HttpRequest, contact_id: int) -> HttpResponse:
    """Pede confirmação e apaga um contato; só o dono pode."""
    contato = get_object_or_404(Contact, pk=contact_id, show=True, owner=request.user)
    if request.method == 'POST':
        contato.delete()
        messages.success(request, 'Contato apagado.')
        return redirect('contact:index')
    contexto = {'contact': contato, 'titulo': 'Apagar contato'}
    return render(request, 'contact/delete.html', contexto)
