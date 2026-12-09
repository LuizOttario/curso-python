"""URLs do projeto."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('blog.urls')),
    path('summernote/', include('django_summernote.urls')),
    path('admin/', admin.site.urls),
    # Só funciona com DEBUG=True; em produção o Nginx serve a mídia.
    *static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT),
]
