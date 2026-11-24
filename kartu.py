"""kartu.py - Kartu & Dek untuk minigame blackjack."""

import random

JENIS = ["♠", "♥", "♦", "♣"]
NILAI = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]


def buat_dek():
    """Membuat 52 kartu (4 jenis x 13 nilai). Kartu = (nilai, jenis)."""
    return [(n, j) for j in JENIS for n in NILAI]


def kocok(dek):
    """Mengocok dek."""
    random.shuffle(dek)


def bagikan(dek, bekas, jumlah=1):
    """Ambil `jumlah` kartu dari dek. Jika dek habis, kartu bekas dikocok ulang."""
    tangan = []
    for _ in range(jumlah):
        if not dek:                      # dek habis -> kocok ulang
            if not bekas:
                raise ValueError("Tidak ada kartu tersisa!")
            dek.extend(bekas)
            bekas.clear()
            kocok(dek)
        tangan.append(dek.pop())
    return tangan


def teks(kartu):
    """Contoh: ('K', '♠') -> 'K♠'"""
    return kartu[0] + kartu[1]


def teks_tangan(tangan):
    """Contoh: 'K♠ A♥'"""
    return " ".join(teks(k) for k in tangan)


def poin(kartu):
    """Nilai blackjack: J/Q/K = 10, A = 11, lainnya sesuai angka."""
    nilai = kartu[0]
    if nilai == "A":
        return 11
    if nilai in ("J", "Q", "K"):
        return 10
    return int(nilai)


if __name__ == "__main__":
    dek = buat_dek()
    bekas = []
    kocok(dek)

    tangan = bagikan(dek, bekas, 2)
    print("Tangan:", teks_tangan(tangan), "| Total:", sum(poin(k) for k in tangan))