"""Views da página inicial."""

from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def index(request: HttpRequest) -> HttpResponse:
    """Página inicial."""
    return render(request, 'home/index.html', {'titulo': 'Início'})
