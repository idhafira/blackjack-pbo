# =============================================================================
# BAGIAN TUGAS : Yazid Ikram Muzakir (C050425021)
# FILE         : web/game/urls.py
# DESKRIPSI    : Routing URL app game (koordinasi nama URL seluruh anggota).
# =============================================================================
"""Daftar URL untuk app game Blackjack."""

from django.urls import path

from . import views, views_dealer, views_info, views_meja, views_skor

urlpatterns = [
    path("", views_meja.menu, name="menu"),
    path("aturan/", views_info.aturan, name="aturan"),
    path("mulai/", views.mulai, name="mulai"),
    path("meja/", views_meja.meja, name="meja"),
    path("hit/", views.hit, name="hit"),
    path("stand/", views.stand, name="stand"),
    path("dealer/", views_dealer.dealer, name="dealer"),
    path("hasil/", views_dealer.hasil, name="hasil"),
    path("skor/", views_skor.papan_skor, name="papan_skor"),
]
