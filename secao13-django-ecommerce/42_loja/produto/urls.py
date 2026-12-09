"""URLs dos produtos."""

from django.urls import path

from . import views

app_name = 'produto'

urlpatterns = [
    path('', views.ListaProdutos.as_view(), name='lista'),
    path('busca/', views.Busca.as_view(), name='busca'),
    path('produto/<slug:slug>/', views.DetalheProduto.as_view(), name='detalhe'),
]
