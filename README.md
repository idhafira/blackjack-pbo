# 🃏 Blackjack Terminal (Python)

Game **Blackjack** berbasis terminal yang dibuat dengan Python untuk tugas **UTS**.
Game ini **tidak menggunakan taruhan, uang, atau chip** (tidak ada unsur judi), hanya skor menang, kalah, dan seri.

## 👥 Anggota Kelompok

| No | Nama | NIM | Modul yang Dikerjakan |
|----|------|-----|-----------------------|
| 1 | Yazid Ikram Muzakir       | C050425021 | `kartu.py` (dek, kocok, bagikan kartu, tampilan kartu)         |
| 2 | Cantika Nurul Latifah     | C050425038 | `logika.py` (hitung nilai, blackjack, bust, pemenang, pesan hasil) |
| 3 | Rizma Sabina              | C050425045 | `pemain.py` (input nama, Hit/Stand, validasi input)            |
| 4 | Varel Timothy Sahabang    | C050425037 | `dealer.py` (giliran dealer otomatis, hasil akhir ronde)       |
| 5 | Muhammad Idhafi Ramadhan  | C050425010 | `main.py` (menu, alur ronde, papan skor)                       |

**Mata Kuliah:** *PEMROGRAMAN BERORIENTASI OBJEK*\
**Dosen pengampu:** *WANVY ARIFHA SAPUTRA, M. Kom.*\
**Kelas / Program Studi:** *3B / Sistem Informasi Kota Cerdas*

## ✨ Fitur

- Dek 52 kartu yang dibuat dan dikocok acak setiap ronde
- Input nama pemain dengan validasi (tidak boleh kosong, hanya huruf dan spasi)
- Aksi pemain **Hit** dan **Stand** dengan validasi input (`1`/`H`/`Hit` atau `2`/`S`/`Stand`)
- Kartu As selalu bernilai 11 (sesuai ketentuan dosen)
- Deteksi **Blackjack** dan **Bust**
- Jika pemain atau dealer langsung mendapat Blackjack di awal, ronde langsung selesai tanpa fase Hit/Stand
- Jika total pemain tepat 21, pemain otomatis Stand
- Dealer otomatis: ambil kartu jika total < 17, berhenti jika total >= 17
- Jika pemain sudah Bust, dealer hanya membuka kartu tanpa mengambil kartu baru
- Kartu kedua dealer tertutup (`[??]`) sampai giliran dealer
- Papan skor (menang, kalah, seri, blackjack, total ronde, persentase menang)
- Bisa bermain beberapa ronde berturut-turut (pilihan "Main lagi? (Y/N)")
- Menu utama dan halaman aturan permainan

## ▶️ Cara Menjalankan

**Kebutuhan:** Python **3.10 atau lebih baru** (tanpa library tambahan). Versi 3.10 diperlukan karena `main.py` memakai `match-case`.

1. Clone repository ini:
   ```bash
   git clone https://github.com/idhafira/blackjack-pbo
   cd blackjack-pbo
   ```
2. Jalankan program utama:
   ```bash
   python main.py
   ```
   (atau `python3 main.py` / `py main.py` di Windows)

> **Catatan:**
> - Pembersih layar memakai perintah `cls`, sehingga program paling cocok dijalankan di **Windows**. Di Linux/macOS layar tidak ikut dibersihkan dan bisa muncul pesan error dari perintah `cls`, tetapi permainan tetap berjalan.
> - Jika simbol kartu (♠ ♥ ♦ ♣) tidak tampil di Command Prompt, gunakan Windows Terminal atau VS Code Terminal.

## 🎮 Aturan Permainan

1. Tujuan: total kartu mendekati **21** tanpa melebihinya.
2. Kartu 2-10 sesuai angka, J/Q/K bernilai 10, **As selalu bernilai 11** (tidak berubah menjadi 1).
3. Pemain dan dealer masing-masing mendapat 2 kartu di awal. Salah satu kartu dealer tertutup.
4. Pemain memilih **Hit** (ambil kartu) atau **Stand** (berhenti).
5. Total lebih dari 21 disebut **Bust** dan langsung kalah. Karena As selalu 11, dua kartu As di awal (total 22) juga langsung Bust.
6. Dealer wajib mengambil kartu jika total < 17 dan berhenti jika total >= 17.
7. **Blackjack** adalah total 21 dengan 2 kartu pertama (As + kartu bernilai 10). Blackjack mengalahkan total 21 biasa. Jika pemain dan dealer sama-sama Blackjack, hasilnya seri.
8. Jika nilai akhir sama, hasilnya **seri**.
9. Tidak ada taruhan atau uang, hanya skor.

## 📋 Menu Permainan

1. Main
2. Aturan Permainan
3. Lihat Skor Sekarang
4. Keluar (jika sudah pernah bermain, papan skor ditampilkan sebelum keluar)

> Skor hanya disimpan selama program berjalan dan tidak ditulis ke file.

## 📁 Struktur Proyek

```
.
├── main.py             # Program utama, menu, alur ronde, papan skor
├── kartu.py            # Dek dan tampilan kartu
├── logika.py           # Aturan nilai dan penentu pemenang
├── pemain.py           # Giliran dan input pemain
├── dealer.py           # Giliran dealer dan hasil akhir ronde
└── README.md
```

Setiap modul selain `main.py` juga bisa dijalankan sendiri untuk uji coba, misalnya `python pemain.py` atau `python dealer.py`.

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
