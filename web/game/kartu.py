# =============================================================================
# BAGIAN TUGAS : Yazid Ikram Muzakir (C050425021)
# FILE         : web/game/kartu.py
# DESKRIPSI    : Modul kartu & dek (disalin dari UTS) ditambah serialisasi
#                ke_session() dan dari_session() untuk Django session (JSON).
# =============================================================================

import random #import modul bawaan python untuk shuffle kartu

JENIS = ["♠", "♥", "♦", "♣"] #konstanta yg isinya absolute
NILAI = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]


def buat_dek(): #fungsi untuk membuat dek 52 kartu
    return [(n, j) for j in JENIS for n in NILAI]


def kocok(dek): #fungsi untuk shuffle dek
    random.shuffle(dek)


def bagikan(dek, bekas, jumlah=1): #ambil `jumlah` kartu dari dek. Jika dek habis, kartu bekas dikocok ulang
    tangan = []
    for _ in range(jumlah):
        if not dek:
            if not bekas:
                raise ValueError("Tidak ada kartu tersisa!")
            dek.extend(bekas)
            bekas.clear()
            kocok(dek)
        tangan.append(dek.pop())
    return tangan


def teks(kartu): # menggabung 2 jenis data kartu jadi 1 
    return kartu[0] + kartu[1]


def teks_tangan(tangan): # menggabung teks kartu di tangan
    return " ".join(teks(k) for k in tangan)


def ke_session(tangan): # mengubah tuple menjadi list untuk tampil di django
    return [[kartu[0], kartu[1]] for kartu in tangan]


def dari_session(data): # Mengubah data kartu dari Django session kembali menjadi daftar tuple
    if not data:
        return []
    return [( str(kartu[0]), str(kartu[1]) ) for kartu in data]
