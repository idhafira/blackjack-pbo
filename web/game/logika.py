# =============================================================================
# BAGIAN TUGAS : Cantika Nurul Latifah (C050425038)
# FILE         : web/game/logika.py
# DESKRIPSI    : Aturan perhitungan nilai kartu (As = 11), deteksi Blackjack &
#                Bust, penentu pemenang, serta format pesan hasil ronde.
# =============================================================================

# Nilai kartu poker
NILAI_KARTU = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 10,
    "Q": 10,
    "K": 10,
    "A": 11,
}
# Menghitung total nilai kartu di tangan dari list kartu
def hitung_nilai_tangan(daftar_kartu):
  total = 0
  for kartu in daftar_kartu:
    # kartu[0] mengambil nilai kartu dari tuple ('K', '♠') -> 'K'
    nilai_str = kartu[0] if isinstance(kartu, tuple) else kartu[:-1]
    total += NILAI_KARTU[nilai_str]
  return total

# Mengecek apakah tangan mendapat Blackjack
def cek_blackjack(daftar_kartu):
  return len(daftar_kartu) == 2 and hitung_nilai_tangan(daftar_kartu) == 21

# Mengecek apakah total nilai tangan melebihi 21 (Bust)
def cek_bust(daftar_kartu):
  return hitung_nilai_tangan(daftar_kartu) > 21

# Menentukan pemenang ronde: 'menang', 'kalah', atau 'seri'
def tentukan_pemenang(kartu_pemain, kartu_dealer):
  nilai_pemain = hitung_nilai_tangan(kartu_pemain)
  nilai_dealer = hitung_nilai_tangan(kartu_dealer)

  pemain_bj = cek_blackjack(kartu_pemain)
  dealer_bj = cek_blackjack(kartu_dealer)

  if cek_bust(kartu_pemain):
    return "kalah"
  if cek_bust(kartu_dealer):
    return "menang"

  if pemain_bj and dealer_bj:
    return "seri"
  if pemain_bj:
    return "menang"
  if dealer_bj:
    return "kalah"

  if nilai_pemain > nilai_dealer:
    return "menang"
  elif nilai_pemain < nilai_dealer:
    return "kalah"
  else:
    return "seri"

# Membuat pesan status hasil ronde untuk ditampilkan di terminal
def format_pesan_hasil(kartu_pemain, kartu_dealer):
  hasil = tentukan_pemenang(kartu_pemain, kartu_dealer)

  if cek_bust(kartu_pemain):
    return "💥 BUST! Nilai kartumu melebihi 21. Kamu kalah."
  elif cek_bust(kartu_dealer):
    return "🎉 Dealer BUST! Nilai kartu dealer melebihi 21. Kamu menang!"
  elif hasil == "menang" and cek_blackjack(kartu_pemain):
    return "🃏 BLACKJACK! Kamu menang dengan nilai 21!"
  elif hasil == "kalah" and cek_blackjack(kartu_dealer):
    return "🃏 Dealer mendapat BLACKJACK! Kamu kalah."
  elif hasil == "menang":
    return "🏆 Selamat! Nilai kartumu lebih tinggi. Kamu menang!"
  elif hasil == "kalah":
    return "❌ Nilai kartu dealer lebih tinggi. Kamu kalah."
  else:
    return "🤝 Hasil SERI! Nilai kartu kalian sama."