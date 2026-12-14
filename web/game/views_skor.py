# =============================================================================
# BAGIAN TUGAS : Varel Timothy Sahabang (C050425037)
# FILE         : web/game/views_skor.py
# DESKRIPSI    : View halaman Papan Skor menggunakan data dari skor.py
#                milik Cantika Nurul Latifah.
# =============================================================================

"""views_skor.py - View halaman Papan Skor pemain."""

from django.shortcuts import render

from .skor import buat_skor_awal, persen_menang, total_ronde


def papan_skor(request):
    """Menampilkan halaman Papan Skor pemain saat ini."""
    nama = request.session.get("nama")
    skor = dict(buat_skor_awal(), **request.session.get("skor", {}))
    konteks = {
        "nama": nama,
        "skor": skor,
        "total_ronde": total_ronde(skor),
        "persen_menang": persen_menang(skor),
        "ronde_aktif": bool(request.session.get("ronde_aktif", False)),
    }
    return render(request, "game/papan_skor.html", konteks)
