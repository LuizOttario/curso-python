"""Formulários de usuário e perfil."""

from typing import Any

from django import forms
from django.contrib.auth import get_user_model, password_validation
from django.core.exceptions import ValidationError
from utils.cpf import limpar_cpf

from .models import PerfilUsuario

User = get_user_model()


class UsuarioForm(forms.ModelForm):
    """Cadastro e atualização; a senha só é obrigatória no cadastro."""

    first_name = forms.CharField(label='Nome', max_length=150)
    last_name = forms.CharField(label='Sobrenome', max_length=150)
    email = forms.EmailField(label='E-mail')
    senha = forms.CharField(
        strip=False, widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'})
    )
    senha2 = forms.CharField(
        label='Confirme a senha',
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
    )

    class Meta:
        model = User
        fields = 'first_name', 'last_name', 'username', 'email'

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields['senha'].required = False
            self.fields['senha'].help_text = 'Deixe em branco para não mudar.'
            self.fields['senha2'].required = False

    def clean_email(self) -> str:
        """O e-mail deve ser único."""
        email: str = self.cleaned_data['email']
        outros = User.objects.exclude(pk=self.instance.pk)
        if outros.filter(email__iexact=email).exists():
            raise ValidationError('Já existe um usuário com este e-mail.')
        return email

    def clean(self) -> dict[str, Any]:
        """Confere se as senhas são iguais."""
        dados = super().clean() or self.cleaned_data
        if dados.get('senha') != dados.get('senha2'):
            self.add_error('senha2', 'As senhas não são iguais.')
        return dados

    def _post_clean(self) -> None:
        # Aqui a instância já tem os dados novos, usados pelos validadores.
        super()._post_clean()
        senha = self.cleaned_data.get('senha')
        if senha:
            try:
                password_validation.validate_password(senha, self.instance)
            except ValidationError as erro:
                self.add_error('senha', erro)

    def save(self, commit: bool = True) -> Any:
        """Guarda a senha com hash, se ela foi digitada."""
        if self.cleaned_data.get('senha'):
            self.instance.set_password(self.cleaned_data['senha'])
        return super().save(commit)


class PerfilForm(forms.ModelForm):
    """Documento e endereço."""

    # Maior que no model para aceitar pontos e traço.
    cpf = forms.CharField(label='CPF', max_length=14)

    class Meta:
        model = PerfilUsuario
        exclude = ('usuario',)
        widgets = {
            'data_nascimento': forms.DateInput(
                format='%Y-%m-%d', attrs={'type': 'date'}
            ),
        }

    def clean_cpf(self) -> str:
        """Valida o CPF; a unicidade é conferida pelo model."""
        return limpar_cpf(self.cleaned_data['cpf'])
