<!-- =========================================================================
     BAGIAN TUGAS : Muhammad Idhafi Ramadhan (C050425010) — Integrasi README UAS
                    & Cantika Nurul Latifah (C050425038) — Bagian Aturan & Cara Menjalankan Web
     ========================================================================= -->
# 🃏 Blackjack PBO (Python & Django)

Game **Blackjack** dengan Python untuk tugas mata kuliah **Pemrograman Berbasis Objek (PBO)**.
Game ini **tidak menggunakan taruhan, uang, atau chip** (tidak ada unsur judi), hanya skor menang, kalah, dan seri.

Proyek ini memiliki dua versi dalam satu repository:

| Versi | Folder | Tampilan | Status |
|-------|--------|----------|--------|
| **Terminal (UTS)** | [`terminal/`](terminal/) | Dimainkan lewat terminal (`input` dan `print`) | ✅ Selesai |
| **Web Django (UAS)** | [`web/`](web/) | Dimainkan lewat browser dengan Bootstrap 5 & Django Session | ✅ Selesai |

## 👥 Anggota Kelompok & Pembagian Tugas

| No | Nama | NIM | Modul Versi Terminal (UTS) | File & Tugas Versi Web Django (UAS) |
|----|------|-----|----------------------------|-------------------------------------|
| 1 | **Yazid Ikram Muzakir** | C050425021 | `kartu.py` | `game/kartu.py` (`ke_session`, `dari_session`), `blackjack_web/urls.py`, `game/urls.py`, `static/game/css/kartu.css`, `templates/game/base.html`, `_kartu.html`, `_panel_pemain.html` |
| 2 | **Cantika Nurul Latifah** | C050425038 | `logika.py` | `game/logika.py`, `game/skor.py`, `game/tests.py`, `game/views_info.py`, `templates/game/aturan.html`, verifikasi `format_pesan_hasil`, bagian Aturan & Cara Menjalankan pada README |
| 3 | **Rizma Sabina** | C050425045 | `pemain.py` | `game/pemain.py` (validasi nama, `aksi_hit`, `aksi_stand`, Auto-Stand 21), `game/forms.py` (`NamaForm`), `game/views.py` (`mulai`, `hit`, `stand`), `templates/game/mulai.html` |
| 4 | **Varel Timothy Sahabang** | C050425037 | `dealer.py` | `game/dealer.py` (`giliran_dealer`, `ringkasan_hasil_akhir`), `game/views_dealer.py` (`dealer`, `hasil`), `game/views_skor.py`, `templates/game/_panel_dealer.html`, `_hasil.html`, `papan_skor.html` |
| 5 | **Muhammad Idhafi Ramadhan** | C050425010 | `main.py` | Setup project (`web/manage.py`, `settings.py`, `requirements.txt`), `game/ronde.py`, `game/views_meja.py` (`menu`, `meja`), `templates/game/menu.html`, `meja.html`, integrasi akhir & `README.md` |

*(Setiap file di dalam `web/` sudah diberi header komentar penanda nama & NIM anggota yang mengerjakannya).*

**Mata Kuliah:** PEMROGRAMAN BERBASIS OBJEK  
**Dosen pengampu:** WANVY ARIFHA SAPUTRA, M. Kom.  
**Kelas / Program Studi:** 3B / Sistem Informasi Kota Cerdas

---

<!-- Bagian Aturan Permainan — Kontribusi: Cantika Nurul Latifah (C050425038) -->
## 🎮 Aturan Permainan

1. Tujuan: total kartu mendekati **21** tanpa melebihinya.
2. Kartu 2–10 bernilai sesuai angkanya, J/Q/K bernilai 10, dan **As (A) selalu bernilai 11**.
3. Pemain dan dealer masing-masing mendapat 2 kartu di awal ronde. Salah satu kartu dealer tertutup (`[??]`).
4. Pemain memilih **Hit** (ambil 1 kartu tambahan) atau **Stand** (berhenti dan simpan nilai).
5. Jika total kartu pemain mencapai tepat **21**, pemain otomatis **Stand**.
6. Total lebih dari 21 disebut **Bust** dan langsung kalah (jika pemain Bust, dealer hanya membuka kartu tanpa mengambil kartu baru).
7. Dealer wajib mengambil kartu jika total < 17, dan berhenti jika total ≥ 17.
8. **Blackjack** adalah total 21 dengan 2 kartu pertama (jika terjadi di awal ronde, ronde langsung selesai dan kartu dealer dibuka).
9. Tidak ada taruhan, chip, atau uang — hanya papan skor menang, kalah, seri, dan jumlah Blackjack.

---

<!-- Bagian Panduan Menjalankan Web — Kontribusi: Cantika Nurul Latifah (C050425038) & Muhammad Idhafi Ramadhan (C050425010) -->
## 🌐 Versi Web (Django — UAS)

Versi web memakai **Django** dan dimainkan lewat browser menggunakan tombol **Hit** dan **Stand** (dilengkapi validasi `POST` & `CSRF`). Seluruh state ronde (`dek`, `tangan_pemain`, `tangan_dealer`, dan `skor`) disimpan di **Django Session**.

### Cara menjalankan

**Kebutuhan:** Python 3.12+ dan Django (lihat `requirements.txt`).

```powershell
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

### Menjalankan Unit Test

```powershell
cd web
python manage.py test
```

### Daftar Halaman & Routing (`game/urls.py`)

| Nama URL | Path | View | Penanggung Jawab | Fungsi |
|----------|------|------|------------------|--------|
| `menu` | `/` | `views_meja.menu` | Idhafi | Menu utama (Main, Aturan, Papan Skor, Keluar/Reset Sesi) |
| `aturan` | `/aturan/` | `views_info.aturan` | Cantika | Halaman aturan resmi permainan |
| `mulai` | `/mulai/` | `views.mulai` | Rizma | Input & validasi nama pemain (`NamaForm`) dan mulai ronde |
| `meja` | `/meja/` | `views_meja.meja` | Idhafi | Meja permainan aktif (kartu kedua dealer tertutup `[??]`) |
| `hit` | `/hit/` | `views.hit` | Rizma | Aksi ambil 1 kartu (`POST` + CSRF, deteksi Bust & Auto-Stand 21) |
| `stand` | `/stand/` | `views.stand` | Rizma | Aksi berhenti (`POST` + CSRF) menuju giliran dealer |
| `dealer` | `/dealer/` | `views_dealer.dealer` | Varel | Eksekusi otomatis giliran dealer (aturan < 17) |
| `hasil` | `/hasil/` | `views_dealer.hasil` | Varel | Membuka semua kartu, pesan hasil, & catat skor 1x per ronde |
| `papan_skor` | `/skor/` | `views_skor.papan_skor` | Varel | Statistik menang, kalah, seri, Blackjack, & persentase menang |

---

## 🖥️ Versi Terminal (UTS)

### Cara menjalankan

**Kebutuhan:** Python 3.10 atau lebih baru (tanpa library tambahan).

```powershell
cd terminal
python main.py
```

---

## 📁 Struktur Repository Lengkap

```text
.
├── README.md                                # [Idhafi & Cantika] Dokumentasi proyek
├── requirements.txt                         # [Idhafi] Daftar dependensi Python/Django
├── .gitignore
├── terminal/                                # Versi Terminal (UTS)
│   ├── main.py                              # [Idhafi]
│   ├── kartu.py                             # [Yazid]
│   ├── logika.py                            # [Cantika]
│   ├── pemain.py                            # [Rizma]
│   └── dealer.py                            # [Varel]
└── web/                                     # Versi Web Django (UAS)
    ├── manage.py                            # [Idhafi]
    ├── blackjack_web/
    │   ├── settings.py                      # [Idhafi] Konfigurasi project Django
    │   └── urls.py                          # [Yazid] Routing utama project
    └── game/
        ├── urls.py                          # [Yazid] Routing URL app game
        ├── kartu.py                         # [Yazid] Dek kartu + ke_session/dari_session
        ├── logika.py                        # [Cantika] Hitung nilai (As=11) & pemenang
        ├── skor.py                          # [Cantika] Perhitungan & catat_skor
        ├── tests.py                         # [Cantika] Unit test & integration test
        ├── views_info.py                    # [Cantika] View halaman aturan
        ├── ronde.py                         # [Idhafi] State mulai_ronde & session helper
        ├── views_meja.py                    # [Idhafi] View menu utama & meja permainan
        ├── pemain.py                        # [Rizma] Validasi nama, aksi_hit, aksi_stand
        ├── forms.py                         # [Rizma] NamaForm
        ├── views.py                         # [Rizma] View mulai, hit, stand (POST + CSRF)
        ├── dealer.py                        # [Varel] Giliran dealer & ringkasan hasil
        ├── views_dealer.py                  # [Varel] View dealer & hasil ronde
        ├── views_skor.py                    # [Varel] View papan skor
        ├── static/game/css/
        │   └── kartu.css                    # [Yazid] Styling meja & warna simbol kartu
        └── templates/game/
            ├── base.html                    # [Yazid] Layout utama Bootstrap 5
            ├── _kartu.html                  # [Yazid] Komponen 1 kartu & kartu [??]
            ├── _panel_pemain.html           # [Yazid] Panel kartu pemain & tombol Hit/Stand
            ├── aturan.html                  # [Cantika] Halaman aturan permainan
            ├── menu.html                    # [Idhafi] Halaman menu utama
            ├── meja.html                    # [Idhafi] Halaman meja permainan
            ├── mulai.html                   # [Rizma] Halaman form input nama
            ├── _panel_dealer.html           # [Varel] Panel kartu dealer
            ├── _hasil.html                  # [Varel] Panel ringkasan hasil & Main lagi
            └── papan_skor.html              # [Varel] Halaman papan skor
```

## 🏷️ Struktur Lama (Arsip)

Struktur awal proyek UTS saat file `.py` masih berada langsung di root repository tersimpan pada branch **`struktur_old`** serta tag **`v1.0-terminal`** dan **`v1.1-terminal`**.

## 📄 Catatan

Proyek ini dibuat untuk keperluan tugas kuliah dan tidak untuk tujuan komersial maupun perjudian.
