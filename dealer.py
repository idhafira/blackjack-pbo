"""dealer.py - Modul Dealer / Komputer untuk minigame blackjack."""

import time

from kartu import bagikan, buat_dek, kocok, teks, teks_tangan
from logika import (
    cek_blackjack,
    cek_bust,
    format_pesan_hasil,
    hitung_nilai_tangan,
    tentukan_pemenang,
)

BATAS_DEALER = 17  # Dealer wajib ambil kartu jika total < 17, berhenti jika >= 17
JEDA_DETIK = 1.0   # Jeda antar aksi dealer supaya terasa seperti permainan sungguhan


def _jeda(detik=JEDA_DETIK):
    """Memberi jeda singkat agar tampilan terminal tidak langsung 'meledak'."""
    time.sleep(detik)


def tampilkan_tangan_dealer(tangan_dealer, tertutup=True):
    """Menampilkan kartu dealer.

    tertutup=True  -> hanya kartu pertama yang terlihat, kartu kedua disembunyikan.
    tertutup=False -> semua kartu dan total nilai dibuka.
    """
    print("\n" + "=" * 40)
    print("Giliran : Dealer")

    if tertutup:
        print(f"Kartu   : {teks(tangan_dealer[0])} [??]")
        print("Total   : ?")
    else:
        print(f"Kartu   : {teks_tangan(tangan_dealer)}")
        print(f"Total   : {hitung_nilai_tangan(tangan_dealer)}")

    print("=" * 40)


def giliran_dealer(tangan_dealer, dek, bekas, pemain_bust=False):
    """Menjalankan giliran dealer otomatis.

    Alur:
    1. Kartu tertutup dibuka.
    2. Selama total < 17, dealer wajib HIT.
    3. Jika total >= 17, dealer STAND (atau BUST jika > 21).

    Jika pemain sudah bust, dealer cukup membuka kartu tanpa mengambil kartu
    baru (dealer sudah pasti menang).
    """
    print("\n🎩 Giliran Dealer! Kartu tertutup dibuka...")
    _jeda()
    tampilkan_tangan_dealer(tangan_dealer, tertutup=False)

    if pemain_bust:
        print("ℹ️  Pemain sudah BUST, dealer tidak perlu mengambil kartu.")
        return tangan_dealer

    while True:
        total = hitung_nilai_tangan(tangan_dealer)

        if cek_blackjack(tangan_dealer):
            print("🃏 Dealer mendapat BLACKJACK!")
            break

        if cek_bust(tangan_dealer):
            print(f"💥 Dealer BUST! Total kartu dealer ({total}) melebihi 21.")
            break

        if total >= BATAS_DEALER:
            print(f"✋ Dealer STAND dengan total nilai {total}.")
            break

        # total < 17 -> dealer wajib HIT
        print(f"👉 Total dealer {total} (< {BATAS_DEALER}), dealer wajib HIT...")
        _jeda()
        kartu_baru = bagikan(dek, bekas, 1)[0]
        tangan_dealer.append(kartu_baru)
        print(f"   Dealer mendapat kartu: {teks(kartu_baru)}")
        tampilkan_tangan_dealer(tangan_dealer, tertutup=False)

    return tangan_dealer


def tampilkan_hasil_akhir(nama, tangan_pemain, tangan_dealer):
    """Menampilkan ringkasan dan hasil akhir ronde."""
    total_pemain = hitung_nilai_tangan(tangan_pemain)
    total_dealer = hitung_nilai_tangan(tangan_dealer)

    print("\n" + "#" * 40)
    print("           HASIL AKHIR RONDE")
    print("#" * 40)
    print(f"{nama:<8}: {teks_tangan(tangan_pemain)}  (Total: {total_pemain})")
    print(f"{'Dealer':<8}: {teks_tangan(tangan_dealer)}  (Total: {total_dealer})")
    print("-" * 40)
    print(format_pesan_hasil(tangan_pemain, tangan_dealer))
    print("#" * 40)

    return tentukan_pemenang(tangan_pemain, tangan_dealer)


if __name__ == "__main__":
    
    # Uji coba mandiri modul dealer.py
    # (pemain di sini disimulasikan agar dealer bisa diuji tanpa pemain.py)
    dek_uji = buat_dek()
    bekas_uji = []
    kocok(dek_uji)

    tangan_pemain_uji = bagikan(dek_uji, bekas_uji, 2)
    tangan_dealer_uji = bagikan(dek_uji, bekas_uji, 2)

    print("Kartu pemain uji:", teks_tangan(tangan_pemain_uji),
          "| Total:", hitung_nilai_tangan(tangan_pemain_uji))

    # Kartu dealer tertutup di awal
    tampilkan_tangan_dealer(tangan_dealer_uji, tertutup=True)

    giliran_dealer(
        tangan_dealer_uji,
        dek_uji,
        bekas_uji,
        pemain_bust=cek_bust(tangan_pemain_uji),
    )
    tampilkan_hasil_akhir("Pemain", tangan_pemain_uji, tangan_dealer_uji)
