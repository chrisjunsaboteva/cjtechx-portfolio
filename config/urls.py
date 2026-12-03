
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.http import HttpResponse

from portfolio.sitemaps import StaticViewSitemap, ProjectSitemap
from portfolio import views


sitemaps = {
    "static": StaticViewSitemap,
    "projects": ProjectSitemap,
}


def robots_txt(request):
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin/\n"
        "Sitemap: https://YOUR-DOMAIN.com/sitemap.xml\n"
    )
    return HttpResponse(content, content_type="text/plain")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("robots.txt", robots_txt, name="robots_txt"),
    path("", include("portfolio.urls")),
]

handler403 = "portfolio.views.custom_403"
handler404 = "portfolio.views.custom_404"
handler500 = "portfolio.views.custom_500"

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
