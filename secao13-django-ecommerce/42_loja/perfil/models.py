"""Dados extras do usuário."""

from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models

ESTADOS = [
    ('AC', 'Acre'), ('AL', 'Alagoas'), ('AP', 'Amapá'), ('AM', 'Amazonas'),
    ('BA', 'Bahia'), ('CE', 'Ceará'), ('DF', 'Distrito Federal'),
    ('ES', 'Espírito Santo'), ('GO', 'Goiás'), ('MA', 'Maranhão'),
    ('MT', 'Mato Grosso'), ('MS', 'Mato Grosso do Sul'), ('MG', 'Minas Gerais'),
    ('PA', 'Pará'), ('PB', 'Paraíba'), ('PR', 'Paraná'), ('PE', 'Pernambuco'),
    ('PI', 'Piauí'), ('RJ', 'Rio de Janeiro'), ('RN', 'Rio Grande do Norte'),
    ('RS', 'Rio Grande do Sul'), ('RO', 'Rondônia'), ('RR', 'Roraima'),
    ('SC', 'Santa Catarina'), ('SP', 'São Paulo'), ('SE', 'Sergipe'),
    ('TO', 'Tocantins'),
]


class PerfilUsuario(models.Model):
    """Documento e endereço do usuário."""

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        verbose_name='usuário',
        on_delete=models.CASCADE,
        related_name='perfil',
    )
    idade = models.PositiveSmallIntegerField()
    data_nascimento = models.DateField('data de nascimento')
    # Guarda só os dígitos, para que a unicidade não dependa da pontuação.
    cpf = models.CharField('CPF', max_length=11, unique=True)
    endereco = models.CharField('endereço', max_length=100)
    numero = models.CharField('número', max_length=10)
    complemento = models.CharField(max_length=50, blank=True)
    bairro = models.CharField(max_length=50)
    cep = models.CharField(
        'CEP',
        max_length=9,
        validators=[
            RegexValidator(r'^[0-9]{5}-?[0-9]{3}$', 'Use o formato 00000-000.')
        ],
    )
    cidade = models.CharField(max_length=50)
    estado = models.CharField(max_length=2, choices=ESTADOS, default='MG')

    class Meta:
        verbose_name = 'perfil'
        verbose_name_plural = 'perfis'

    def __str__(self) -> str:
        return str(self.usuario)
