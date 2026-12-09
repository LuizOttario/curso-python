"""Disponibiliza a configuração do site em todos os templates."""

from django.http import HttpRequest

from .models import SiteSetup


def site_setup(request: HttpRequest) -> dict[str, SiteSetup]:
    """Retorna a configuração salva ou uma padrão, ainda não salva."""
    setup = SiteSetup.objects.prefetch_related('menu').first()
    return {'site_setup': setup or SiteSetup(pk=0, title='Blog', description='')}
