# =============================================================================
# BAGIAN TUGAS : Cantika Nurul Latifah (C050425038)
# FILE         : web/game/skor.py
# DESKRIPSI    : Pengelolaan papan skor pemain (dipindah dari main.py UTS)
#                ditambah fungsi catat_skor(skor, hasil, blackjack).
# =============================================================================

def buat_skor_awal(): #bikin dictionary skor awal
    return {"menang": 0, "kalah": 0, "seri": 0, "blackjack": 0}

def total_ronde(skor): #hitung ronde yang sudah dimainkan
    return skor["menang"] + skor["kalah"] + skor["seri"]

def persen_menang(skor): #menghitung persentase kemenangan
    total = total_ronde(skor)
    return skor["menang"] / total * 100 if total else 0.0

def catat_skor(skor, hasil, blackjack=False): #bikin dictionary dari hasil akhir 1 ronde
    # hasil: "menang" / "kalah" / "seri"
    # blackjack: True jika pemain mendapat Blackjack
    skor_baru = skor.copy()   # skor lama tidak diubah
    skor_baru[hasil] += 1
    if blackjack:
        skor_baru["blackjack"] += 1
    return skor_baru