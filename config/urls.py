from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from core.sitemaps import StaticViewSitemap
from core.views import robots_txt

sitemaps = {
    "static": StaticViewSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('portal.urls')),
    path('', include('core.urls')),
    path('services/', include('services.urls')),
    path('projects/', include('projects.urls')),
    path('careers/', include('careers.urls')),
    path('quote/', include('quotes.urls')),
    path('contact/', include('contact.urls')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', robots_txt, name='robots_txt'),
]

# WhiteNoise only serves STATIC_ROOT; serve uploaded media the same way in
# production since there is no S3/CDN, backed by the Render Persistent Disk.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
