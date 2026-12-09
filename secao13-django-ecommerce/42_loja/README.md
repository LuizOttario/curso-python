# Loja virtual em Django

E-commerce com catálogo, carrinho, cadastro de clientes e pedidos. O pagamento é simulado.

## O que faz

- produtos com variações, promoção, estoque e imagem redimensionada
- busca e paginação
- carrinho na sessão, mantido ao entrar ou se cadastrar
- cadastro com CPF validado e único
- pedido que confere e baixa o estoque dentro de uma transação
- cada cliente só vê os próprios pedidos

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # troque a chave
python manage.py migrate
python manage.py createsuperuser
python manage.py criar_produtos   # opcional: produtos de exemplo
python manage.py runserver
```

Acesse http://127.0.0.1:8000. Os produtos são cadastrados em `/admin/`.

## Testes

```bash
python manage.py test
```
