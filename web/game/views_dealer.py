# =============================================================================
# BAGIAN TUGAS : Varel Timothy Sahabang (C050425037)
# FILE         : web/game/views_dealer.py
# DESKRIPSI    : View giliran dealer dan view hasil akhir ronde. Hanya view
#                hasil yang memanggil catat_skor() tepat sekali per ronde.
# =============================================================================

"""views_dealer.py - View eksekusi giliran dealer dan tampilan hasil ronde."""

from django.shortcuts import redirect, render

from .dealer import data_panel_dealer, giliran_dealer, ringkasan_hasil_akhir
from .kartu import ke_session
from .logika import cek_bust
from .pemain import data_panel_pemain
from .ronde import ambil_ronde_dari_session
from .skor import catat_skor, persen_menang, total_ronde


def dealer(request):
    """Menjalankan giliran dealer otomatis lalu mengarahkan ke halaman hasil."""
    state = ambil_ronde_dari_session(request.session)
    if state is None:
        return redirect("mulai")

    if not state["ronde_selesai"]:
        pemain_bust = cek_bust(state["tangan_pemain"])
        tangan_akhir = giliran_dealer(
            state["tangan_dealer"],
            state["dek"],
            state["bekas"],
            pemain_bust=pemain_bust,
        )
        request.session["tangan_dealer"] = ke_session(tangan_akhir)
        request.session["dek"] = ke_session(state["dek"])
        request.session["bekas"] = ke_session(state["bekas"])
        request.session["ronde_aktif"] = False
        request.session["ronde_selesai"] = True

    return redirect("hasil")


def hasil(request):
    """Menampilkan hasil akhir ronde dan mencatat skor tepat satu kali per ronde."""
    state = ambil_ronde_dari_session(request.session)
    if state is None:
        return redirect("mulai")

    if state["ronde_aktif"] and not state["ronde_selesai"]:
        return redirect("meja")

    ringkasan = ringkasan_hasil_akhir(
        state["nama"],
        state["tangan_pemain"],
        state["tangan_dealer"],
    )

    skor = state["skor"]
    if not state["skor_dicatat"]:
        skor = catat_skor(
            skor,
            ringkasan["pemenang"],
            blackjack=ringkasan["pemain_blackjack"],
        )
        request.session["skor"] = skor
        request.session["skor_dicatat"] = True
        ronde_ke = total_ronde(skor)
    else:
        ronde_ke = state["ronde_ke"]

    konteks = {
        "nama": state["nama"],
        "ronde_ke": ronde_ke,
        "ronde_selesai": True,
        "blackjack_awal": state["blackjack_awal"],
        "hasil_ronde": ringkasan,
        "panel_dealer": data_panel_dealer(state["tangan_dealer"], tertutup=False),
        "panel_pemain": data_panel_pemain(state["nama"], state["tangan_pemain"], selesai=True),
        "skor": skor,
        "total_ronde": total_ronde(skor),
        "persen_menang": persen_menang(skor),
    }
    return render(request, "game/meja.html", konteks)
