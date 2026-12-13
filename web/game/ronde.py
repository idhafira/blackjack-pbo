# =============================================================================
# BAGIAN TUGAS : Muhammad Idhafi Ramadhan (C050425010)
# FILE         : web/game/ronde.py
# DESKRIPSI    : Pengelolaan state ronde & sesi permainan (diadaptasi dari
#                mainkan_ronde dan sesi_permainan pada main.py UTS tanpa
#                input, print, maupun cls).
# =============================================================================
"""ronde.py - Inisialisasi ronde dan pembacaan/penyimpanan state ke session."""

from .kartu import bagikan, buat_dek, dari_session, ke_session, kocok
from .logika import cek_blackjack, cek_bust
from .skor import buat_skor_awal, total_ronde


def mulai_ronde(nama, skor=None):
    """Membuat state awal satu ronde baru Blackjack.

    Membagikan masing-masing 2 kartu untuk pemain dan dealer dari dek 52 kartu
    yang telah dikocok, lalu memeriksa apakah langsung terjadi Blackjack di awal
    ronde (atau Bust awal A+A=22).
    """
    if skor is None:
        skor = buat_skor_awal()
    else:
        skor = dict(buat_skor_awal(), **skor)

    dek = buat_dek()
    kocok(dek)
    bekas = []
    tangan_pemain = bagikan(dek, bekas, 2)
    tangan_dealer = bagikan(dek, bekas, 2)

    blackjack_awal = cek_blackjack(tangan_pemain) or cek_blackjack(tangan_dealer)
    pemain_bust_awal = cek_bust(tangan_pemain)

    return {
        "nama": nama,
        "skor": skor,
        "dek": dek,
        "bekas": bekas,
        "tangan_pemain": tangan_pemain,
        "tangan_dealer": tangan_dealer,
        "ronde_ke": total_ronde(skor) + 1,
        "blackjack_awal": blackjack_awal,
        "pemain_bust_awal": pemain_bust_awal,
        "ronde_aktif": not blackjack_awal,
        "ronde_selesai": blackjack_awal,
        "skor_dicatat": False,
    }


def simpan_ronde_ke_session(session, state):
    """Menyimpan seluruh state ronde ke dalam request.session (format JSON-safe)."""
    session["nama"] = state["nama"]
    session["skor"] = state["skor"]
    session["dek"] = ke_session(state["dek"])
    session["bekas"] = ke_session(state.get("bekas", []))
    session["tangan_pemain"] = ke_session(state["tangan_pemain"])
    session["tangan_dealer"] = ke_session(state["tangan_dealer"])
    session["blackjack_awal"] = bool(state.get("blackjack_awal", False))
    session["ronde_aktif"] = bool(state.get("ronde_aktif", True))
    session["ronde_selesai"] = bool(state.get("ronde_selesai", False))
    session["skor_dicatat"] = bool(state.get("skor_dicatat", False))


def ambil_ronde_dari_session(session):
    """Mengambil state ronde dari request.session dan mengubah kartu kembali ke tuple.

    Mengembalikan None jika belum ada ronde yang tersimpan di session.
    """
    nama = session.get("nama")
    if not nama or "tangan_pemain" not in session or "tangan_dealer" not in session:
        return None

    skor = dict(buat_skor_awal(), **session.get("skor", {}))
    tangan_pemain = dari_session(session.get("tangan_pemain", []))
    tangan_dealer = dari_session(session.get("tangan_dealer", []))
    dek = dari_session(session.get("dek", []))
    bekas = dari_session(session.get("bekas", []))
    skor_dicatat = bool(session.get("skor_dicatat", False))

    ronde_ke = total_ronde(skor) if skor_dicatat else total_ronde(skor) + 1

    return {
        "nama": nama,
        "skor": skor,
        "dek": dek,
        "bekas": bekas,
        "tangan_pemain": tangan_pemain,
        "tangan_dealer": tangan_dealer,
        "ronde_ke": ronde_ke,
        "blackjack_awal": bool(session.get("blackjack_awal", False)),
        "ronde_aktif": bool(session.get("ronde_aktif", False)),
        "ronde_selesai": bool(session.get("ronde_selesai", False)),
        "skor_dicatat": skor_dicatat,
    }


def reset_sesi_permainan(session):
    """Menghapus data sesi permainan saat pemain memilih Keluar / Reset Sesi."""
    for kunci in (
        "nama",
        "skor",
        "dek",
        "bekas",
        "tangan_pemain",
        "tangan_dealer",
        "blackjack_awal",
        "ronde_aktif",
        "ronde_selesai",
        "skor_dicatat",
    ):
        session.pop(kunci, None)
