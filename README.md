# 🃏 Blackjack Terminal (Python)

Game **Blackjack** berbasis terminal yang dibuat dengan Python untuk tugas **UTS**. Game ini **tidak menggunakan taruhan, uang, atau chip** (tidak ada unsur judi), hanya skor menang, kalah, dan seri.

## 👥 Anggota Kelompok

| No | Nama                     | NIM        | Modul yang Dikerjakan                                  |
| -- | ------------------------ | ---------- | ------------------------------------------------------ |
| 1  | Yazid Ikram Muzakir    | C050425021 | `kartu.py` (dek, kocok, ambil kartu, tampilan kartu)   |
| 2  | Cantika Nurul Latifah      | C050425038 | `logika.py` (hitung nilai, blackjack, bust, pemenang)  |
| 3  | Rizma Sabina             | C050425045 | `pemain.py` (input nama, Hit/Stand, validasi input)    |
| 4  | Varel Timothy Sahabang   | C050425037 | `dealer.py` (giliran dealer otomatis, hasil ronde)     |
| 5  | Muhammad Idhafi Ramadhan | C050425010 | `main.py` (menu, alur ronde, papan skor, riwayat skor) |

**Mata Kuliah:** *Pemrograman Berbasis Objek*
**Dosen Pengampu:** *Wanvy Arifha Saputra, M. Kom.*
**Kelas / Program Studi:** *3B / Sistem Informasi Kota Cerdas*

## ✨ Fitur

- Dek 52 kartu yang dikocok acak setiap ronde
- Aksi pemain **Hit** dan **Stand** dengan validasi input
- Kartu As selalu bernilai 11 (sesuai ketentuan dosen)
- Deteksi **Blackjack** dan **Bust**
- Dealer otomatis: ambil kartu jika total < 17, berhenti jika total >= 17
- Kartu kedua dealer tertutup sampai giliran dealer
- Papan skor (menang, kalah, seri, blackjack, persentase menang)
- Riwayat skor disimpan ke file `riwayat_skor.txt` saat keluar dari game dan bisa dilihat lewat menu
- Menu utama dan halaman aturan permainan

## ▶️ Cara Menjalankan

**Kebutuhan:** Python 3.7 atau lebih baru (tanpa library tambahan).

1. Clone repository ini:

   ```
   git clone https://github.com/idhafira/blackjack-pbo.git
   cd blackjack-pbo
   ```

2. Jalankan program utama:

   ```
   python main.py
   ```

   (atau `python3 main.py` / `py main.py` di Windows)

> Jika simbol kartu (♠ ♥ ♦ ♣) tidak tampil di Command Prompt, gunakan Windows Terminal atau VS Code Terminal.

## 🎮 Aturan Permainan

1. Tujuan: total kartu mendekati **21** tanpa melebihinya.
2. Kartu 2-10 sesuai angka, J/Q/K bernilai 10, **As selalu bernilai 11**.
3. Pemain dan dealer masing-masing mendapat 2 kartu di awal.
4. Pemain memilih **Hit** (ambil kartu) atau **Stand** (berhenti).
5. Total lebih dari 21 disebut **Bust** dan langsung kalah.
6. Dealer wajib mengambil kartu jika total < 17.
7. **Blackjack** adalah total 21 dengan 2 kartu pertama.
8. Tidak ada taruhan atau uang, hanya skor.

## 📋 Menu Permainan

1. Main
2. Aturan Permainan
3. Lihat Skor Sekarang
4. Lihat Riwayat Skor (file)
5. Keluar (skor otomatis disimpan ke `riwayat_skor.txt`)

## 📁 Struktur Proyek

```
.
├── main.py             # Program utama, menu, skor, riwayat
├── kartu.py            # Dek dan tampilan kartu
├── logika.py           # Aturan nilai dan penentu pemenang
├── pemain.py           # Giliran dan input pemain
├── dealer.py           # Giliran dealer dan hasil ronde
├── riwayat_skor.txt    # Dibuat otomatis setelah bermain
└── README.md
```

## 📸 Contoh Tampilan

```
Dealer  : [9♣] [??]
Budi    : [5♠] [4♦]  (Total: 9)

Pilih aksi - (H)it atau (S)tand:
```

## 📄 Catatan

Proyek ini dibuat untuk keperluan tugas UTS dan tidak untuk tujuan komersial maupun perjudian.
