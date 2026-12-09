"""Cadastro, login e atualização de usuários."""

from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from contact.forms import RegisterForm, RegisterUpdateForm


def register(request: HttpRequest) -> HttpResponse:
    """Cadastra um usuário."""
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Usuário cadastrado. Entre para continuar.')
        return redirect('contact:login')
    return render(request, 'contact/form.html', {'form': form, 'titulo': 'Cadastro'})


def login_view(request: HttpRequest) -> HttpResponse:
    """Faz login e volta para a página pedida."""
    form = AuthenticationForm(request, data=request.POST or None)
    if form.is_valid():
        auth.login(request, form.get_user())
        messages.success(request, 'Você entrou.')
        destino = request.GET.get('next', '')
        # Só redireciona para o próprio site (evita open redirect).
        if url_has_allowed_host_and_scheme(
            destino, {request.get_host()}, request.is_secure()
        ):
            return redirect(destino)
        return redirect('contact:index')
    return render(request, 'contact/form.html', {'form': form, 'titulo': 'Entrar'})


@require_POST
def logout_view(request: HttpRequest) -> HttpResponse:
    """Encerra a sessão."""
    auth.logout(request)
    messages.info(request, 'Você saiu.')
    return redirect('contact:login')


@login_required
def user_update(request: HttpRequest) -> HttpResponse:
    """Atualiza os dados do usuário logado."""
    # Busca de novo: o formulário altera a instância mesmo quando há erro.
    usuario = auth.get_user_model().objects.get(pk=request.user.pk)
    form = RegisterUpdateForm(request.POST or None, instance=usuario)
    if form.is_valid():
        auth.update_session_auth_hash(request, form.save())
        messages.success(request, 'Dados atualizados.')
        return redirect('contact:user_update')
    return render(request, 'contact/form.html', {'form': form, 'titulo': 'Meus dados'})
