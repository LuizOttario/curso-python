"""Configuração do admin."""

from django.contrib import admin

from .models import Category, Contact


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    """Lista de contatos no admin."""

    list_display = 'id', 'first_name', 'last_name', 'phone', 'show'
    ordering = ('-id',)
    search_fields = 'id', 'first_name', 'last_name'
    list_per_page = 20
    list_editable = 'first_name', 'last_name', 'show'
    list_display_links = 'id', 'phone'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Lista de categorias no admin."""

    list_display = ('name',)
    ordering = ('name',)
