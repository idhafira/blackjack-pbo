# =============================================================================
# BAGIAN TUGAS : Muhammad Idhafi Ramadhan (C050425010)
# FILE         : web/game/views_meja.py
# DESKRIPSI    : View halaman Menu Utama (Main, Aturan, Skor, Keluar) dan
#                view Meja Permainan saat giliran pemain berlangsung.
# =============================================================================
"""views_meja.py - View Menu Utama dan Meja Permainan."""

from django.contrib import messages
from django.shortcuts import redirect, render

from .dealer import data_panel_dealer
from .logika import cek_bust, hitung_nilai_tangan
from .pemain import data_panel_pemain
from .ronde import ambil_ronde_dari_session, reset_sesi_permainan
from .skor import buat_skor_awal, persen_menang, total_ronde


def menu(request):
    """Menampilkan halaman Menu Utama (dan memproses aksi Keluar / Reset Sesi)."""
    if request.method == "POST" and request.POST.get("aksi") == "keluar":
        nama_lama = request.session.get("nama")
        skor_lama = dict(buat_skor_awal(), **request.session.get("skor", {}))
        jumlah_ronde = total_ronde(skor_lama)
        reset_sesi_permainan(request.session)
        if nama_lama and jumlah_ronde > 0:
            messages.success(
                request,
                f"Terima kasih sudah bermain, {nama_lama}! Total {jumlah_ronde} ronde "
                f"(Menang: {skor_lama['menang']}, Kalah: {skor_lama['kalah']}, Seri: {skor_lama['seri']}).",
            )
        else:
            messages.info(request, "Terima kasih sudah bermain! Sesi permainan telah direset.")
        return redirect("menu")

    nama = request.session.get("nama")
    skor = dict(buat_skor_awal(), **request.session.get("skor", {}))
    konteks = {
        "nama": nama,
        "skor": skor,
        "total_ronde": total_ronde(skor),
        "persen_menang": persen_menang(skor),
        "ronde_aktif": bool(request.session.get("ronde_aktif", False)),
    }
    return render(request, "game/menu.html", konteks)


def meja(request):
    """Menampilkan halaman Meja Permainan ketika giliran pemain sedang aktif."""
    state = ambil_ronde_dari_session(request.session)
    if state is None:
        return redirect("mulai")

    if state["ronde_selesai"] or not state["ronde_aktif"]:
        return redirect("hasil")

    # Jika pemain langsung Bust (A + A = 22) atau mencapai tepat 21 -> lanjut ke dealer
    if cek_bust(state["tangan_pemain"]) or hitung_nilai_tangan(state["tangan_pemain"]) == 21:
        return redirect("dealer")

    konteks = {
        "nama": state["nama"],
        "ronde_ke": state["ronde_ke"],
        "ronde_selesai": False,
        "blackjack_awal": state["blackjack_awal"],
        "panel_dealer": data_panel_dealer(state["tangan_dealer"], tertutup=True),
        "panel_pemain": data_panel_pemain(state["nama"], state["tangan_pemain"], selesai=False),
        "skor": state["skor"],
        "total_ronde": total_ronde(state["skor"]),
        "persen_menang": persen_menang(state["skor"]),
    }
    return render(request, "game/meja.html", konteks)
