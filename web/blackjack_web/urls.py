# =============================================================================
# BAGIAN TUGAS : Yazid Ikram Muzakir (C050425021)
# FILE         : web/blackjack_web/urls.py
# DESKRIPSI    : Routing utama project Django menuju app game.
# =============================================================================
"""URL configuration for blackjack_web project."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("game.urls")),
]
