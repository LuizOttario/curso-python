"""Models da agenda."""

from django.conf import settings
from django.db import models
from django.utils import timezone


class Category(models.Model):
    """Categoria de um contato."""

    name = models.CharField('nome', max_length=50)

    class Meta:
        verbose_name = 'categoria'
        verbose_name_plural = 'categorias'

    def __str__(self) -> str:
        return self.name


class Contact(models.Model):
    """Contato da agenda."""

    first_name = models.CharField('nome', max_length=50)
    last_name = models.CharField('sobrenome', max_length=50, blank=True)
    phone = models.CharField('telefone', max_length=50)
    email = models.EmailField('e-mail', max_length=254, blank=True)
    created_date = models.DateTimeField('criado em', default=timezone.now)
    description = models.TextField('descrição', blank=True)
    show = models.BooleanField('mostrar', default=True)
    picture = models.ImageField('foto', blank=True, upload_to='pictures/%Y/%m/')
    category = models.ForeignKey(
        Category,
        verbose_name='categoria',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name='dono',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = 'contato'
        verbose_name_plural = 'contatos'

    def __str__(self) -> str:
        return f'{self.first_name} {self.last_name}'.strip()
