"""Ajustes de apps de terceiros."""

from django_summernote.apps import DjangoSummernoteConfig


class SummernoteConfig(DjangoSummernoteConfig):
    """Mantém o tipo de id das migrações do pacote e evita um aviso do Django."""

    default_auto_field = 'django.db.models.AutoField'
