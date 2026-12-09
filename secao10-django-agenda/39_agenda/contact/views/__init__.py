"""Views da agenda, separadas por assunto."""

from .contact_forms import create, delete, update
from .contact_views import contact, index, search
from .user_forms import login_view, logout_view, register, user_update

__all__ = [
    'contact',
    'create',
    'delete',
    'index',
    'login_view',
    'logout_view',
    'register',
    'search',
    'update',
    'user_update',
]
