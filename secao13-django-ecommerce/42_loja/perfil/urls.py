"""URLs de usuários."""

from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views

app_name = 'perfil'

urlpatterns = [
    path('', views.dados, name='dados'),
    path(
        'login/',
        LoginView.as_view(
            template_name='perfil/login.html',
            next_page='produto:lista',
            extra_context={'titulo': 'Entrar'},
        ),
        name='login',
    ),
    path('logout/', LogoutView.as_view(next_page='produto:lista'), name='logout'),
]
