# =============================================================================
# BAGIAN TUGAS : Rizma Sabina (C050425045)
# FILE         : web/game/pemain.py
# DESKRIPSI    : Validasi nama pemain, pemisahan aksi Hit dan Stand tanpa
#                input()/print(), fitur Auto-Stand pada total 21, serta
#                penyusunan data konteks untuk _panel_pemain.html (Yazid).
# =============================================================================
"""pemain.py - Logika aksi pemain & validasi nama untuk Blackjack Web."""

from .kartu import bagikan
from .logika import cek_blackjack, cek_bust, hitung_nilai_tangan


def validasi_nama(nama_mentah):
    """Memvalidasi nama pemain (tidak boleh kosong, hanya huruf dan spasi).

    Mengembalikan tuple (nama_bersih, pesan_error):
    - Jika sah   : ("Budi Santoso", None)
    - Jika gagal : (None, "Pesan kesalahan...")
    """
    if nama_mentah is None:
        return None, "Nama tidak boleh kosong! Silakan masukkan nama pemain."

    nama = nama_mentah.strip()
    if not nama:
        return None, "Nama tidak boleh kosong! Silakan masukkan nama pemain."

    if not all(karakter.isalpha() or karakter.isspace() for karakter in nama):
        return None, "Nama hanya boleh berisi huruf dan spasi!"

    return " ".join(nama.split()), None


def aksi_hit(tangan_pemain, dek, bekas=None):
    """Menjalankan aksi Hit (ambil 1 kartu tambahan dari dek).

    Mempertahankan aturan Auto-Stand saat total kartu tepat 21.
    Mengembalikan dict berisi kartu baru, tangan terbaru, total, bust, dan auto_stand.
    """
    if bekas is None:
        bekas = []

    kartu_baru = bagikan(dek, bekas, 1)[0]
    tangan_pemain.append(kartu_baru)
    total = hitung_nilai_tangan(tangan_pemain)
    bust = cek_bust(tangan_pemain)
    auto_stand = (not bust) and (total == 21)

    return {
        "kartu_baru": kartu_baru,
        "tangan_pemain": tangan_pemain,
        "total": total,
        "bust": bust,
        "auto_stand": auto_stand,
    }


def aksi_stand(tangan_pemain):
    """Menjalankan aksi Stand (pemain berhenti dan menyimpan nilai tangan saat ini)."""
    return {
        "tangan_pemain": tangan_pemain,
        "total": hitung_nilai_tangan(tangan_pemain),
        "stand": True,
    }


def data_panel_pemain(nama, tangan_pemain, selesai=False):
    """Menyiapkan data yang dibutuhkan template _panel_pemain.html milik Yazid."""
    return {
        "nama": nama,
        "kartu": tangan_pemain,
        "total": hitung_nilai_tangan(tangan_pemain),
        "blackjack": cek_blackjack(tangan_pemain),
        "bust": cek_bust(tangan_pemain),
        "selesai": selesai,
    }
