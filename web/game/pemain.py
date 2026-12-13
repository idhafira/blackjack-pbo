# =============================================================================
# BAGIAN TUGAS : Rizma Sabina (C050425045)
# FILE         : web/game/pemain.py
# DESKRIPSI    : Validasi nama pemain, pemisahan aksi Hit dan Stand tanpa
#                input()/print(), fitur Auto-Stand pada total 21, serta
#                penyusunan data konteks untuk _panel_pemain.html (Yazid).
# ============================================================================= 

from .kartu import bagikan
from .logika import cek_blackjack, cek_bust, hitung_nilai_tangan


def validasi_nama(nama):
    """Mengembalikan (nama_bersih, None) atau (None, pesan_error)."""
    nama = nama.strip()

    if not nama:
        return None, "Nama tidak boleh kosong!"

    if not all(karakter.isalpha() or karakter.isspace() for karakter in nama):
        return None, "Nama hanya boleh berisi huruf dan spasi!"

    return " ".join(nama.split()), None


def status_tangan(tangan_pemain):
    """Mengembalikan 'blackjack', 'bust', '21', atau 'lanjut'."""
    if cek_blackjack(tangan_pemain):
        return "blackjack"
    if cek_bust(tangan_pemain):
        return "bust"
    if hitung_nilai_tangan(tangan_pemain) == 21:
        return "21"  # otomatis Stand
    return "lanjut"


def aksi_hit(tangan_pemain, dek, bekas):
    """Menambah satu kartu, lalu mengembalikan status tangan."""
    tangan_pemain.extend(bagikan(dek, bekas, 1))
    return status_tangan(tangan_pemain)


def aksi_stand(tangan_pemain):
    """Mengakhiri giliran dan mengembalikan total nilai pemain."""
    return hitung_nilai_tangan(tangan_pemain)

def data_panel_pemain(nama, tangan_pemain, selesai=False):
    """Menyiapkan data untuk _panel_pemain.html."""
    status = status_tangan(tangan_pemain)
    return {
        "nama": nama,
        "kartu": tangan_pemain,
        "total": hitung_nilai_tangan(tangan_pemain),
        "blackjack": status == "blackjack",
        "bust": status == "bust",
        "selesai": selesai or status != "lanjut",
    }