from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # URL per cambiare lingua con il form { % url 'set_language' % }
    path("i18n/", include("django.conf.urls.i18n")),
    
    # Admin
    path("admin/", admin.site.urls),

    # Tutte le pagine del blog (home, destinations, blog, about, etc.)
    path("", include("blog.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
