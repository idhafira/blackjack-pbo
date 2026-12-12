# 🃏 Blackjack PBO (Python)

Game **Blackjack** dengan Python untuk tugas mata kuliah **Pemrograman Berbasis Objek (PBO)**.
Game ini **tidak menggunakan taruhan, uang, atau chip** (tidak ada unsur judi), hanya skor menang, kalah, dan seri.

Proyek ini punya dua versi dalam satu repository:

| Versi | Folder | Tampilan | Status |
|-------|--------|----------|--------|
| **Terminal** | [`terminal/`](terminal/) | Dimainkan lewat terminal (`input` dan `print`) | ✅ Selesai |
| **Web (Django)** | [`web/`](web/) | Dimainkan lewat browser | 🚧 Dalam pengerjaan |

## 👥 Anggota Kelompok

| No | Nama | NIM | Modul Versi Terminal |
|----|------|-----|----------------------|
| 1 | Yazid Ikram Muzakir       | C050425021 | `kartu.py` (dek, kocok, bagikan kartu, tampilan kartu) |
| 2 | Cantika Nurul Latifah     | C050425038 | `logika.py` (hitung nilai, blackjack, bust, pemenang, pesan hasil) |
| 3 | Rizma Sabina              | C050425045 | `pemain.py` (input nama, Hit/Stand, validasi input) |
| 4 | Varel Timothy Sahabang    | C050425037 | `dealer.py` (giliran dealer otomatis, hasil ronde) |
| 5 | Muhammad Idhafi Ramadhan  | C050425010 | `main.py` (menu, alur ronde, papan skor) |

Pembagian tugas versi web (Django) menyusul setelah kerangka project selesai.

**Mata Kuliah:** PEMROGRAMAN BERBASIS OBJEK  
**Dosen pengampu:** WANVY ARIFHA SAPUTRA, M. Kom.  
**Kelas / Program Studi:** 3B / Sistem Informasi Kota Cerdas

## 🎮 Aturan Permainan

1. Tujuan: total kartu mendekati **21** tanpa melebihinya.
2. Kartu 2-10 sesuai angka, J/Q/K bernilai 10, **As selalu bernilai 11**.
3. Pemain dan dealer masing-masing mendapat 2 kartu di awal. Satu kartu dealer tertutup.
4. Pemain memilih **Hit** (ambil kartu) atau **Stand** (berhenti).
5. Total lebih dari 21 disebut **Bust** dan langsung kalah.
6. Dealer wajib mengambil kartu jika total < 17, dan berhenti jika total ≥ 17.
7. **Blackjack** adalah total 21 dengan 2 kartu pertama.
8. Tidak ada taruhan atau uang, hanya skor.

## 🖥️ Versi Terminal

### Fitur

- Dek 52 kartu yang dikocok acak setiap ronde
- Aksi **Hit** dan **Stand** dengan validasi input
- Deteksi **Blackjack** dan **Bust**
- Dealer otomatis, kartu kedua dealer tertutup sampai giliran dealer
- Pesan hasil ronde (menang, kalah, atau seri)
- Papan skor (menang, kalah, seri, blackjack, persentase menang)
- Menu utama dan halaman aturan permainan

### Cara menjalankan

**Kebutuhan:** Python 3.10 atau lebih baru (tanpa library tambahan). Layar dibersihkan dengan perintah `cls`, jadi program dirancang untuk terminal Windows.

```bash
git clone https://github.com/idhafira/blackjack-pbo.git
cd blackjack-pbo/terminal
python main.py
```

(atau `py main.py` di Windows)

> Jika simbol kartu (♠ ♥ ♦ ♣) atau emoji tidak tampil di Command Prompt, gunakan Windows Terminal atau terminal di VS Code.

### Menu

1. Main
2. Aturan Permainan
3. Lihat Skor Sekarang
4. Keluar

Skor hanya tersimpan selama program berjalan.

### Menguji per modul

Beberapa modul bisa dijalankan sendiri untuk uji coba, contohnya:

```bash
python kartu.py
python pemain.py
python dealer.py
```

## 🌐 Versi Web (Django)

> 🚧 **Sedang dikerjakan.** Bagian ini akan diperbarui setelah versi web selesai.

Versi web memakai **Django** dan dimainkan lewat browser dengan tombol **Hit** dan **Stand**. Status ronde disimpan di session.

### Cara menjalankan

**Kebutuhan:** Python 3.12 atau lebih baru dan Django (lihat `requirements.txt`).

```bash
git clone https://github.com/idhafira/blackjack-pbo.git
cd blackjack-pbo
python -m venv .venv
.venv\Scripts\activate          # PowerShell (Git Bash: source .venv/Scripts/activate)
python -m pip install -r requirements.txt
cd web
python manage.py migrate
python manage.py runserver
```

Buka `http://127.0.0.1:8000/` di browser.

### Rencana halaman

| Halaman | Fungsi |
|---------|--------|
| Menu | Input nama pemain dan mulai permainan |
| Meja permainan | Kartu pemain dan dealer, tombol Hit dan Stand |
| Hasil ronde | Menang, kalah, atau seri, dan tombol Main lagi |
| Papan skor | Menang, kalah, seri, blackjack, dan persentase menang |
| Aturan | Aturan permainan |

## 📁 Struktur Repository

```
.
├── README.md
├── requirements.txt
├── .gitignore
├── terminal/               # Versi terminal
│   ├── main.py             # Program utama, menu, papan skor
│   ├── kartu.py            # Dek dan tampilan kartu
│   ├── logika.py           # Aturan nilai, penentu pemenang, pesan hasil
│   ├── pemain.py           # Giliran dan input pemain
│   └── dealer.py           # Giliran dealer dan hasil ronde
└── web/                    # Versi Django
    ├── manage.py
    ├── blackjack_web/      # Pengaturan project (settings.py, urls.py)
    └── game/               # App permainan
```

## 🏷️ Struktur Lama (Arsip)

Struktur awal proyek, saat semua file `.py` masih berada langsung di root repository, tersimpan di:

- Branch **`struktur_old`**
- Tag **`v1.0-terminal`** dan **`v1.1-terminal`**

Untuk menjalankannya dari titik tersebut:

```bash
git checkout struktur_old
python main.py
```

Setelah selesai, kembali ke versi terbaru dengan `git checkout master`.

## 🔀 Alur Kerja Git

1. Setiap anggota bekerja di branch sendiri (contoh: `nama-nim`) dan hanya mengubah file bagiannya.
2. Sebelum mulai bekerja: `git checkout master`, lalu `git pull origin master`.
3. Setelah selesai, `git push` lalu buat **Pull Request** ke `master`.
4. Jangan meng-commit `.venv/`, `db.sqlite3`, dan `__pycache__/` (sudah ada di `.gitignore`).

## 📄 Catatan
 
Proyek ini dibuat untuk keperluan tugas kuliah dan tidak untuk tujuan komersial maupun perjudian.