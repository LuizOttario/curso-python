"""Formulários de contatos e usuários."""

from typing import Any

from django import forms
from django.contrib.auth import get_user_model, password_validation
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError

from .models import Contact

User = get_user_model()


def validar_email_unico(email: str, usuario_id: int | None = None) -> str:
    """Impede que dois usuários tenham o mesmo e-mail."""
    if User.objects.filter(email__iexact=email).exclude(pk=usuario_id).exists():
        raise ValidationError('Já existe um usuário com este e-mail.', code='unique')
    return email


class ContactForm(forms.ModelForm):
    """Cria e atualiza contatos."""

    class Meta:
        model = Contact
        fields = (
            'first_name',
            'last_name',
            'phone',
            'email',
            'description',
            'category',
            'picture',
        )
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'Nome do contato'}),
            'phone': forms.TextInput(attrs={'placeholder': '(31) 98888-7777'}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'picture': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }

    def clean_first_name(self) -> str:
        """O nome não pode ter números."""
        first_name: str = self.cleaned_data['first_name']
        if any(letra.isdigit() for letra in first_name):
            raise ValidationError('O nome não pode ter números.', code='invalid')
        return first_name

    def clean(self) -> dict[str, Any]:
        """Nome e sobrenome devem ser diferentes."""
        dados = super().clean() or self.cleaned_data
        nome = dados.get('first_name')
        if nome and nome == dados.get('last_name'):
            self.add_error('last_name', 'O sobrenome não pode ser igual ao nome.')
        return dados


class RegisterForm(UserCreationForm):
    """Cadastro de usuário."""

    first_name = forms.CharField(label='Nome', min_length=3, max_length=150)
    last_name = forms.CharField(label='Sobrenome', min_length=2, max_length=150)
    email = forms.EmailField(label='E-mail')

    class Meta:
        model = User
        fields = 'first_name', 'last_name', 'email', 'username'

    def clean_email(self) -> str:
        """O e-mail deve ser único."""
        return validar_email_unico(self.cleaned_data['email'])


class RegisterUpdateForm(forms.ModelForm):
    """Atualização dos dados do usuário, com senha opcional."""

    first_name = forms.CharField(label='Nome', min_length=3, max_length=150)
    last_name = forms.CharField(label='Sobrenome', min_length=2, max_length=150)
    email = forms.EmailField(label='E-mail')
    password1 = forms.CharField(
        label='Nova senha',
        required=False,
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
        help_text='Deixe em branco para manter a senha atual.',
    )
    password2 = forms.CharField(
        label='Confirme a nova senha',
        required=False,
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
    )

    class Meta:
        model = User
        fields = 'first_name', 'last_name', 'email', 'username'

    def clean_email(self) -> str:
        """O e-mail deve ser único, sem contar o do próprio usuário."""
        return validar_email_unico(self.cleaned_data['email'], self.instance.pk)

    def clean(self) -> dict[str, Any]:
        """Valida a senha apenas se ela foi digitada."""
        dados = super().clean() or self.cleaned_data
        senha = dados.get('password1')
        if senha != dados.get('password2'):
            self.add_error('password2', 'As senhas não são iguais.')
        elif senha:
            try:
                password_validation.validate_password(senha, self.instance)
            except ValidationError as erros:
                self.add_error('password1', erros)
        return dados

    def save(self, commit: bool = True) -> Any:
        """Troca a senha se uma nova foi digitada."""
        usuario = super().save(commit=False)
        if self.cleaned_data.get('password1'):
            usuario.set_password(self.cleaned_data['password1'])
        if commit:
            usuario.save()
        return usuario
