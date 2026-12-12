# 🃏 Blackjack PBO (Python)

Game **Blackjack** dengan Python untuk tugas mata kuliah **Pemrograman Berbasis Objek (PBO)**.
Game ini **tidak menggunakan taruhan, uang, atau chip** (tidak ada unsur judi), hanya skor menang, kalah, dan seri.

Proyek ini punya dua versi dalam satu repository:

| Versi | Folder | Tampilan | Status |
|-------|--------|----------|--------|
| **Terminal** | [`terminal/`](terminal/) | Dimainkan lewat terminal (`input` dan `print`) | ✅ Selesai |
| **Web (Django)** | [`web/`](web/) | Dimainkan lewat browser | 🚧 Dalam pengerjaan |

## 👥 Anggota Kelompok

| No | Nama | NIM | Versi Terminal | Versi Web (Django) |
|----|------|-----|----------------|--------------------|
| 1 | Cantika Nurul Latifah     | C050425021 | `kartu.py` (dek, kocok, bagikan kartu, tampilan kartu) | Class `Kartu` dan `Dek`, tampilan kartu |
| 2 | Yazid Ikram Muzakir       | C050425038 | `logika.py` (hitung nilai, blackjack, bust, pemenang) | Class `Tangan`, logika aturan, unit test, halaman aturan |
| 3 | Rizma Sabina              | C050425045 | `pemain.py` (input nama, Hit/Stand, validasi input) | Class `Pemain`, form nama, aksi Hit dan Stand |
| 4 | Varel Timothy Sahabang    | C050425037 | `dealer.py` (giliran dealer otomatis, hasil ronde) | Class `Dealer`, giliran dealer, hasil ronde |
| 5 | Muhammad Idhafi Ramadhan  | C050425010 | `main.py` (menu, alur ronde, papan skor, riwayat skor) | Project Django, model, class `Permainan`, menu, skor, riwayat, integrasi |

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
- Papan skor (menang, kalah, seri, blackjack, persentase menang)
- Riwayat skor disimpan ke `riwayat_skor.txt` saat keluar dan bisa dilihat lewat menu

### Cara menjalankan

**Kebutuhan:** Python 3.10 atau lebih baru (tanpa library tambahan).

```bash
git clone https://github.com/idhafira/blackjack-pbo.git
cd blackjack-pbo/terminal
python main.py
```

(atau `python3 main.py` / `py main.py` di Windows)

> Jika simbol kartu (♠ ♥ ♦ ♣) tidak tampil di Command Prompt, gunakan Windows Terminal atau terminal di VS Code.

### Menu

1. Main
2. Aturan Permainan
3. Lihat Skor Sekarang
4. Lihat Riwayat Skor (file)
5. Keluar (skor otomatis disimpan ke `riwayat_skor.txt`)

### Menguji per modul

Setiap modul bisa dijalankan sendiri untuk uji coba, contohnya:

```bash
python kartu.py
python pemain.py
```

## 🌐 Versi Web (Django)

> 🚧 **Sedang dikerjakan.** Bagian ini akan diperbarui setelah versi web selesai.

Versi web memakai **Django** dan dimainkan lewat browser dengan tombol **Hit** dan **Stand**. Logika game ditulis sebagai class Python (`Kartu`, `Dek`, `Tangan`, `Pemain`, `Dealer`, `Permainan`) di folder `engine/`, tanpa `input()` dan `print()`. Status ronde disimpan di session, sedangkan riwayat ronde disimpan di database.

### Cara menjalankan

**Kebutuhan:** Python 3.12 atau lebih baru dan Django (lihat `requirements.txt`).

```bash
cd blackjack-pbo
python -m venv .venv
.venv\Scripts\activate          # Windows (PowerShell)
python -m pip install -r requirements.txt
cd web
python manage.py migrate
python manage.py runserver
```

Buka `http://127.0.0.1:8000/` di browser. Untuk mengakses halaman admin, buat akun dengan `python manage.py createsuperuser`, lalu buka `/admin/`.

### Rencana halaman

| Halaman | Fungsi |
|---------|--------|
| Menu | Input nama pemain dan mulai permainan |
| Meja permainan | Kartu pemain dan dealer, tombol Hit dan Stand |
| Hasil ronde | Menang, kalah, atau seri, dan tombol Main lagi |
| Papan skor | Menang, kalah, seri, blackjack, dan persentase menang |
| Riwayat | Daftar ronde yang sudah dimainkan (dari database) |
| Aturan | Aturan permainan |

## 📁 Struktur Repository

```
.
├── README.md
├── requirements.txt
├── .gitignore
├── terminal/               # Versi terminal
│   ├── main.py             # Program utama, menu, skor, riwayat
│   ├── kartu.py            # Dek dan tampilan kartu
│   ├── logika.py           # Aturan nilai dan penentu pemenang
│   ├── pemain.py           # Giliran dan input pemain
│   └── dealer.py           # Giliran dealer dan hasil ronde
└── web/                    # Versi Django
    ├── manage.py
    ├── blackjack_web/      # Pengaturan project (settings.py, urls.py)
    └── game/               # App permainan
        ├── engine/         # Logika game (class Python murni)
        ├── models.py       # Riwayat ronde
        ├── views.py
        ├── urls.py
        ├── templates/game/
        └── static/game/
```

## 🏷️ Struktur Lama (Arsip)

Struktur awal proyek, saat semua file `.py` masih berada langsung di root repository, tersimpan di:

- Branch **`struktur_old`**
- Tag **`v1.0-terminal`**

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
4. Jangan meng-commit `.venv/`, `db.sqlite3`, `__pycache__/`, dan `riwayat_skor.txt` (sudah ada di `.gitignore`).

## 📄 Catatan

Proyek ini dibuat untuk keperluan tugas kuliah dan tidak untuk tujuan komersial maupun perjudian.