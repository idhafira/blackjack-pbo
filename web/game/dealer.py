# =============================================================================
# BAGIAN TUGAS : Varel Timothy Sahabang (C050425037)
# FILE         : web/game/dealer.py
# DESKRIPSI    : Logika giliran dealer otomatis tanpa time.sleep()/print(),
#                penyusunan data panel dealer (tertutup/terbuka), dan fungsi
#                ringkasan_hasil_akhir pengganti tampilkan_hasil_akhir.
# =============================================================================

"""dealer.py - Modul Dealer & ringkasan hasil akhir ronde untuk Blackjack Web."""

from .kartu import bagikan
from .logika import (cek_blackjack,cek_bust,format_pesan_hasil,hitung_nilai_tangan,tentukan_pemenang,)

BATAS_DEALER = 17  # Dealer wajib ambil kartu jika total < 17, berhenti jika >= 17


def giliran_dealer(tangan_dealer, dek, bekas=None, pemain_bust=False):
    """Menjalankan giliran dealer secara otomatis dan mengembalikan tangan akhir.

    Aturan:
    - Jika pemain sudah Bust, dealer hanya membuka kartu tanpa mengambil kartu baru.
    - Selama total kartu dealer < 17 (dan bukan Blackjack/Bust), dealer wajib ambil kartu.
    - Jika total >= 17, dealer berhenti (Stand).
    """
    if bekas is None:
        bekas = []

    if pemain_bust:
        return tangan_dealer

    while True:
        total = hitung_nilai_tangan(tangan_dealer)

        if cek_blackjack(tangan_dealer) or cek_bust(tangan_dealer) or total >= BATAS_DEALER:
            break

        kartu_baru = bagikan(dek, bekas, 1)[0]
        tangan_dealer.append(kartu_baru)

    return tangan_dealer


def ringkasan_hasil_akhir(nama, tangan_pemain, tangan_dealer):
    """Mengembalikan ringkasan hasil akhir ronde (total, pesan hasil, dan pemenang).

    Menggantikan tampilkan_hasil_akhir() dari versi terminal UTS.
    """
    total_pemain = hitung_nilai_tangan(tangan_pemain)
    total_dealer = hitung_nilai_tangan(tangan_dealer)
    pemenang = tentukan_pemenang(tangan_pemain, tangan_dealer)
    pesan_hasil = format_pesan_hasil(tangan_pemain, tangan_dealer)

    return {
        "nama": nama,
        "total_pemain": total_pemain,
        "total_dealer": total_dealer,
        "pemenang": pemenang,
        "pesan_hasil": pesan_hasil,
        "pemain_blackjack": cek_blackjack(tangan_pemain),
        "dealer_blackjack": cek_blackjack(tangan_dealer),
        "pemain_bust": cek_bust(tangan_pemain),
        "dealer_bust": cek_bust(tangan_dealer),
    }


def data_panel_dealer(tangan_dealer, tertutup=True):
    """Menyiapkan data konteks untuk template _panel_dealer.html."""
    if tertutup and tangan_dealer:
        return {
            "tertutup": True,
            "kartu_terbuka": [tangan_dealer[0]],
            "jumlah_tertutup": max(1, len(tangan_dealer) - 1),
            "total": "?",
            "blackjack": False,
            "bust": False,
        }

    return {
        "tertutup": False,
        "kartu_terbuka": tangan_dealer,
        "jumlah_tertutup": 0,
        "total": hitung_nilai_tangan(tangan_dealer),
        "blackjack": cek_blackjack(tangan_dealer),
        "bust": cek_bust(tangan_dealer),
    }
