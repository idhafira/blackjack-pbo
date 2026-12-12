# 🃏 Blackjack Terminal (Python)

Game **Blackjack** berbasis terminal yang dibuat dengan Python untuk tugas **UTS**. Game ini **tidak menggunakan taruhan, uang, atau chip** (tidak ada unsur judi), hanya skor menang, kalah, dan seri.

## 👥 Anggota Kelompok

| No | Nama                     | NIM        | Modul yang Dikerjakan                                           |
| -- | ------------------------ | ---------- | --------------------------------------------------------------- |
| 1  | Yazid Ikram Muzakir    | C050425021 | `kartu.py` (dek, kocok, bagikan kartu, tampilan kartu)          |
| 2  | Cantika Nurul Latifah      | C050425038 | `logika.py` (hitung nilai, blackjack, bust, pemenang, pesan hasil) |
| 3  | Rizma Sabina             | C050425045 | `pemain.py` (input nama, Hit/Stand, validasi input)             |
| 4  | Varel Timothy Sahabang   | C050425037 | `dealer.py` (giliran dealer otomatis, hasil akhir ronde)        |
| 5  | Muhammad Idhafi Ramadhan | C050425010 | `main.py` (menu, aturan, alur ronde, papan skor)                |

**Mata Kuliah:** *Pemrograman Berbasis Objek*
**Dosen Pengampu:** *Wanvy Arifha Saputra, M. Kom.*
**Kelas / Program Studi:** *3B / Sistem Informasi Kota Cerdas*

## ✨ Fitur

- Dek 52 kartu (4 jenis x 13 nilai) yang dikocok acak setiap ronde
- Input nama pemain dengan validasi (tidak boleh kosong, hanya huruf dan spasi)
- Aksi pemain **Hit** dan **Stand** dengan validasi input (`1`/`H` untuk Hit, `2`/`S` untuk Stand)
- Kartu As selalu bernilai 11 (sesuai ketentuan dosen)
- Deteksi **Blackjack** dan **Bust**
- Pemain otomatis Stand jika total tepat 21
- Dealer otomatis: ambil kartu jika total < 17, berhenti jika total >= 17
- Kartu kedua dealer tertutup (`[??]`) sampai giliran dealer
- Jika pemain Bust, dealer hanya membuka kartu tanpa mengambil kartu baru
- Jika ada Blackjack di awal ronde, ronde langsung selesai tanpa Hit/Stand
- Pesan hasil ronde (menang, kalah, seri, bust, blackjack)
- Papan skor (menang, kalah, seri, blackjack, total ronde, persentase menang)
- Menu utama dan halaman aturan permainan

## ▶️ Cara Menjalankan

**Kebutuhan:**
- Python **3.10 atau lebih baru** (program memakai `match-case`)
- Windows (layar dibersihkan dengan perintah `cls`)
- Tanpa library tambahan

1. Clone repository ini:

   ```
   git clone https://github.com/idhafira/blackjack-pbo.git
   cd blackjack-pbo
   ```

2. Jalankan program utama:

   ```
   python main.py
   ```

   (atau `py main.py` di Windows)

> Jika simbol kartu (♠ ♥ ♦ ♣) tidak tampil di Command Prompt, gunakan Windows Terminal atau VS Code Terminal.

## 🎮 Aturan Permainan

1. Tujuan: total kartu mendekati **21** tanpa melebihinya.
2. Kartu 2-10 sesuai angka, J/Q/K bernilai 10, **As selalu bernilai 11**.
3. Pemain dan dealer masing-masing mendapat 2 kartu di awal. Salah satu kartu dealer tertutup.
4. Pemain memilih **Hit** (ambil kartu) atau **Stand** (berhenti).
5. Total lebih dari 21 disebut **Bust** dan langsung kalah.
6. Dealer wajib mengambil kartu jika total < 17 dan berhenti jika total >= 17.
7. **Blackjack** adalah total 21 dengan 2 kartu pertama.
8. Tidak ada taruhan atau uang, hanya skor menang, kalah, dan seri.

## 📋 Menu Permainan

1. Main (bisa dilanjutkan beberapa ronde sampai memilih berhenti)
2. Aturan Permainan
3. Lihat Skor Sekarang
4. Keluar

## 📁 Struktur Proyek

```
.
├── main.py     # Program utama: menu, aturan, alur ronde, papan skor
├── kartu.py    # Dek, kocok, bagikan kartu, tampilan kartu
├── logika.py   # Nilai kartu, blackjack, bust, penentu pemenang, pesan hasil
├── pemain.py   # Input nama, giliran pemain, Hit/Stand
├── dealer.py   # Giliran dealer dan hasil akhir ronde
└── README.md
```

Modul `kartu.py`, `pemain.py`, dan `dealer.py` juga bisa dijalankan sendiri untuk uji coba (`python dealer.py`).

## 📸 Contoh Tampilan

```
========================================
Giliran : Dealer
Kartu   : 9♣ [??]
Total   : ?
========================================

========================================
Giliran : Budi
Kartu   : 5♠ 4♦
Total   : 9
========================================

Pilih aksi:
  [1] Hit   (Ambil 1 kartu lagi)
  [2] Stand (Berhenti dan simpan nilai)
Masukkan pilihan (1/2 atau H/S):
```

## 📄 Catatan

Proyek ini dibuat untuk keperluan tugas UTS dan tidak untuk tujuan komersial maupun perjudian.
