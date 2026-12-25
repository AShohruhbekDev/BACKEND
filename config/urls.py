from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    path("api/auth/", include("authentication.urls")),
    path("api/", include("myapp.urls")),
]

# Rasmlar DEBUG o'chiq bo'lganda ham ko'rinishi uchun (kichik loyiha uchun yetarli)
urlpatterns += [
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
]
