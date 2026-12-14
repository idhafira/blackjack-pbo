# =============================================================================
# BAGIAN TUGAS : Rizma Sabina (C050425045)
# FILE         : web/game/views.py
# DESKRIPSI    : View mulai, hit, dan stand dengan validasi POST serta CSRF.
# =============================================================================
"""views.py - View untuk memulai permainan serta aksi Hit dan Stand pemain."""

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import NamaForm
from .kartu import ke_session
from .pemain import aksi_hit, aksi_stand
from .ronde import ambil_ronde_dari_session, mulai_ronde, simpan_ronde_ke_session
from .skor import buat_skor_awal


def mulai(request):
    """Halaman input nama pemain (GET) dan memulai ronde baru (POST + CSRF)."""
    nama_sesi = request.session.get("nama", "")
    mode_ganti = request.GET.get("ganti") == "1"

    if request.method == "POST":
        form = NamaForm(request.POST)
        if form.is_valid():
            nama_baru = form.cleaned_data["nama"]
            # Jika pemain yang sama melanjutkan sesi, pertahankan skornya.
            # Jika ganti nama pemain baru, mulai dari skor awal.
            if nama_sesi and nama_baru.lower() == nama_sesi.lower() and request.POST.get("reset_skor") != "1":
                skor = dict(buat_skor_awal(), **request.session.get("skor", {}))
            else:
                skor = buat_skor_awal()

            state = mulai_ronde(nama_baru, skor)
            simpan_ronde_ke_session(request.session, state)

            if state["blackjack_awal"]:
                return redirect("hasil")
            if state["pemain_bust_awal"]:
                return redirect("dealer")
            return redirect("meja")
    else:
        if request.session.get("ronde_aktif") and not mode_ganti:
            return redirect("meja")

        nilai_awal = "" if mode_ganti else nama_sesi
        form = NamaForm(initial={"nama": nilai_awal})

    return render(
        request,
        "game/mulai.html",
        {
            "form": form,
            "nama_sesi": nama_sesi,
            "mode_ganti": mode_ganti,
        },
    )


@require_POST
def hit(request):
    """Memproses aksi Hit pemain (wajib POST + CSRF)."""
    state = ambil_ronde_dari_session(request.session)
    if state is None:
        return redirect("mulai")
    if state["ronde_selesai"] or not state["ronde_aktif"]:
        return redirect("hasil")

    hasil_hit = aksi_hit(state["tangan_pemain"], state["dek"], state["bekas"])
    request.session["dek"] = ke_session(state["dek"])
    request.session["bekas"] = ke_session(state["bekas"])
    request.session["tangan_pemain"] = ke_session(hasil_hit["tangan_pemain"])

    if hasil_hit["bust"]:
        return redirect("dealer")

    if hasil_hit["auto_stand"]:
        messages.info(request, "🎯 Total kartumu tepat 21! Otomatis Stand.")
        return redirect("dealer")

    return redirect("meja")


@require_POST
def stand(request):
    """Memproses aksi Stand pemain (wajib POST + CSRF) dan lanjut ke giliran dealer."""
    state = ambil_ronde_dari_session(request.session)
    if state is None:
        return redirect("mulai")
    if state["ronde_selesai"] or not state["ronde_aktif"]:
        return redirect("hasil")

    aksi_stand(state["tangan_pemain"])
    return redirect("dealer")
