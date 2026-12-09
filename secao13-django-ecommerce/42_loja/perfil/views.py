"""Cadastro e atualização de usuários."""

from django.contrib import messages
from django.contrib.auth import get_user_model, login, update_session_auth_hash
from django.db import transaction
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from .forms import PerfilForm, UsuarioForm
from .models import PerfilUsuario


def dados(request: HttpRequest) -> HttpResponse:
    """Cadastra um visitante ou atualiza o usuário logado."""
    usuario = perfil = None
    if request.user.is_authenticated:
        # Busca de novo: o formulário altera a instância mesmo quando há erro.
        usuario = get_user_model().objects.get(pk=request.user.pk)
        perfil = PerfilUsuario.objects.filter(usuario=usuario).first()

    form_usuario = UsuarioForm(request.POST or None, instance=usuario)
    form_perfil = PerfilForm(request.POST or None, instance=perfil)

    # A lista valida os dois, para mostrar todos os erros de uma vez.
    if all([form_usuario.is_valid(), form_perfil.is_valid()]):
        with transaction.atomic():
            salvo = form_usuario.save()
            form_perfil.instance.usuario = salvo
            form_perfil.save()
        if usuario:
            update_session_auth_hash(request, salvo)
        else:
            # O login de um visitante mantém a sessão e, com ela, o carrinho.
            login(request, salvo)
        messages.success(request, 'Dados salvos.')
        if request.session.get('carrinho'):
            return redirect('pedido:resumo')
        return redirect('perfil:dados')

    contexto = {
        'form_usuario': form_usuario,
        'form_perfil': form_perfil,
        'titulo': 'Meus dados' if usuario else 'Cadastro',
    }
    return render(request, 'perfil/dados.html', contexto)
