"""Admin das configurações do site."""

from django.contrib import admin
from django.http import HttpRequest

from .models import MenuLink, SiteSetup


class MenuLinkInline(admin.TabularInline):
    """Links do menu dentro da configuração."""

    model = MenuLink
    extra = 1


@admin.register(SiteSetup)
class SiteSetupAdmin(admin.ModelAdmin):
    """Permite apenas uma configuração."""

    list_display = 'title', 'description'
    inlines = (MenuLinkInline,)

    def has_add_permission(self, request: HttpRequest) -> bool:
        return (
            super().has_add_permission(request) and not SiteSetup.objects.exists()
        )
