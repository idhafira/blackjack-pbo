# =============================================================================
# BAGIAN TUGAS : Cantika Nurul Latifah (C050425038)
# FILE         : web/game/views_info.py
# DESKRIPSI    : View untuk menampilkan halaman Aturan Permainan.
# =============================================================================

from django.shortcuts import render

def aturan(request): #Menampilkan halaman aturan permainan Blackjack.
    daftar_aturan = [
        "Tujuan permainan adalah mendapatkan total nilai kartu mendekati 21 tanpa melebihinya.",
        "Kartu angka 2–10 bernilai sesuai angkanya, sedangkan J, Q, dan K bernilai 10.",
        "Kartu As (A) selalu bernilai 11 (tidak berubah menjadi 1).",
        "Pada awal ronde, pemain dan dealer masing-masing mendapat 2 kartu. Salah satu kartu dealer tertutup ([??]).",
        "Pemain memilih aksi Hit (ambil 1 kartu tambahan) atau Stand (berhenti dan simpan nilai).",
        "Jika total kartu melebihi 21, kondisi tersebut disebut BUST dan langsung kalah.",
        "Dealer wajib mengambil kartu (Hit) selama total nilainya < 17, dan berhenti (Stand) jika total >= 17.",
        "Blackjack adalah total nilai tepat 21 yang diperoleh dari 2 kartu pertama.",
        "Permainan ini tidak menggunakan taruhan, chip, atau uang — hanya mencatat skor menang, kalah, dan seri.",
    ]
    return render(request, "game/aturan.html", {"daftar_aturan": daftar_aturan})
