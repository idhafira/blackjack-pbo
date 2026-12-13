# =============================================================================
# BAGIAN TUGAS : Rizma Sabina (C050425045)
# FILE         : web/game/views.py
# DESKRIPSI    : View mulai, hit, dan stand dengan validasi POST serta CSRF.
# =============================================================================

from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .forms import NamaForm
from .kartu import dari_session, ke_session
from .pemain import aksi_hit, status_tangan
from .ronde import mulai_ronde


@require_http_methods(["GET", "POST"])
def mulai(request):
    """Menampilkan form nama, lalu memulai ronde baru."""
    form = NamaForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        ronde = mulai_ronde(form.cleaned_data["nama"], request.session.get("skor"))

        for kunci in ("dek", "bekas", "tangan_pemain", "tangan_dealer"):
            request.session[kunci] = ke_session(ronde[kunci])

        request.session["nama"] = ronde["nama"]
        request.session["skor"] = ronde["skor"]
        request.session["ronde_aktif"] = True
        request.session["giliran_selesai"] = False

        # Blackjack di awal langsung ke giliran dealer
        if status_tangan(ronde["tangan_pemain"]) != "lanjut":
            request.session["giliran_selesai"] = True
            return redirect("dealer")

        return redirect("meja")

    return render(request, "game/mulai.html", {"form": form})


@require_POST
def hit(request):
    """Menambah satu kartu untuk pemain."""
    if not request.session.get("ronde_aktif"):
        return redirect("mulai")
    if request.session.get("giliran_selesai"):
        return redirect("dealer")

    dek = dari_session(request.session["dek"])
    bekas = dari_session(request.session["bekas"])
    tangan = dari_session(request.session["tangan_pemain"])

    status = aksi_hit(tangan, dek, bekas)

    request.session["dek"] = ke_session(dek)
    request.session["bekas"] = ke_session(bekas)
    request.session["tangan_pemain"] = ke_session(tangan)

    if status != "lanjut":  # bust atau tepat 21
        request.session["giliran_selesai"] = True
        return redirect("dealer")

    return redirect("meja")


@require_POST
def stand(request):
    """Mengakhiri giliran pemain."""
    if not request.session.get("ronde_aktif"):
        return redirect("mulai")

    request.session["giliran_selesai"] = True
    return redirect("dealer")