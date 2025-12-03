from django.contrib import admin
from .models import Post, Category, Destination


class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "country")  # solo per avere una tabellina carina in admin

    class Media:
        css = {
            "all": (
                "https://unpkg.com/leaflet/dist/leaflet.css",  # CSS di Leaflet (CDN)
                "blog/admin_map.css",                         # tuo CSS personalizzato
            )
        }
        js = (
            "https://unpkg.com/leaflet/dist/leaflet.js",      # JS di Leaflet (CDN)
            "blog/admin_map.js",                             # tuo JS per la mappa in admin
        )


admin.site.register(Post)
admin.site.register(Category)
admin.site.register(Destination, DestinationAdmin)
