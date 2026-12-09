"""URLs do carrinho e dos pedidos."""

from django.urls import path

from . import views

app_name = 'pedido'

urlpatterns = [
    path('carrinho/', views.ver_carrinho, name='carrinho'),
    path('carrinho/adicionar/', views.adicionar, name='adicionar'),
    path('carrinho/remover/<int:variacao_id>/', views.remover, name='remover'),
    path('resumo/', views.resumo, name='resumo'),
    path('salvar/', views.salvar, name='salvar'),
    path('pagar/<int:pk>/', views.pagar, name='pagar'),
    path('pedidos/', views.ListaPedidos.as_view(), name='lista'),
    path('pedidos/<int:pk>/', views.DetalhePedido.as_view(), name='detalhe'),
]
