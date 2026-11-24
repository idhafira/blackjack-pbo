"""pemain.py - Modul Pemain & Aksi untuk minigame blackjack."""

from kartu import bagikan, buat_dek, kocok, teks, teks_tangan
from logika import cek_blackjack, cek_bust, hitung_nilai_tangan


def input_nama_pemain():
    """Meminta dan memvalidasi input nama pemain dari terminal."""
    while True:
        nama = input("Masukkan nama pemain: ").strip()

        if not nama:
            print("❌ Nama tidak boleh kosong! Silakan coba lagi.")
            continue

        if not all(karakter.isalpha() or karakter.isspace() for karakter in nama):
            print("❌ Nama hanya boleh berisi huruf dan spasi!")
            continue

        return " ".join(nama.split())


def tampilkan_tangan_pemain(nama, tangan_pemain):
    """Menampilkan daftar kartu dan total nilai tangan pemain saat ini."""
    kartu_str = teks_tangan(tangan_pemain)
    total = hitung_nilai_tangan(tangan_pemain)

    print("\n" + "=" * 40)
    print(f"Giliran : {nama}")
    print(f"Kartu   : {kartu_str}")
    print(f"Total   : {total}")
    print("=" * 40)


def pilih_aksi():
    """Meminta pilihan aksi Hit atau Stand dengan validasi input."""
    while True:
        print("\nPilih aksi:")
        print("  [1] Hit   (Ambil 1 kartu lagi)")
        print("  [2] Stand (Berhenti dan simpan nilai)")

        pilihan = input("Masukkan pilihan (1/2 atau H/S): ").strip().lower()

        if not pilihan:
            print("❌ Input tidak boleh kosong! Masukkan 1 (Hit) atau 2 (Stand).")
            continue

        if pilihan in ("1", "h", "hit"):
            return "hit"
        elif pilihan in ("2", "s", "stand"):
            return "stand"
        else:
            print("❌ Pilihan tidak valid! Hanya terima 1/H (Hit) atau 2/S (Stand).")


def giliran_pemain(nama, tangan_pemain, dek, bekas):
    """Menjalankan seluruh alur giliran pemain hingga Stand, 21, atau Bust."""
    while True:
        tampilkan_tangan_pemain(nama, tangan_pemain)
        total = hitung_nilai_tangan(tangan_pemain)

        if cek_blackjack(tangan_pemain):
            print(f"🃏 BLACKJACK! {nama} langsung mendapat 21!")
            break

        if cek_bust(tangan_pemain):
            print(f"💥 BUST! Total kartu {nama} ({total}) melebihi 21.")
            break

        if total == 21:
            print(f"🎯 Total kartu {nama} tepat 21! Otomatis Stand.")
            break

        aksi = pilih_aksi()

        if aksi == "hit":
            kartu_baru = bagikan(dek, bekas, 1)[0]
            tangan_pemain.append(kartu_baru)
            print(f"👉 {nama} melakukan HIT dan mendapat kartu: {teks(kartu_baru)}")
        else:
            print(f"✋ {nama} memilih STAND dengan total nilai {total}.")
            break

    return tangan_pemain


if __name__ == "__main__":
    # Uji coba mandiri modul pemain.py
    dek_uji = buat_dek()
    bekas_uji = []
    kocok(dek_uji)

    nama_pemain = input_nama_pemain()
    tangan_awal = bagikan(dek_uji, bekas_uji, 2)
    tangan_akhir = giliran_pemain(nama_pemain, tangan_awal, dek_uji, bekas_uji)

    print("\n--- Ringkasan Akhir Giliran ---")
    print("Pemain :", nama_pemain)
    print("Kartu  :", teks_tangan(tangan_akhir))
    print("Total  :", hitung_nilai_tangan(tangan_akhir))
