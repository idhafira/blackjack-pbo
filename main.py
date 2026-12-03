# main.py - Program utama: menu, alur ronde, dan papan skor
import os

from kartu import buat_dek, kocok, bagikan
from logika import cek_blackjack, cek_bust
from pemain import input_nama_pemain, giliran_pemain
from dealer import tampilkan_tangan_dealer, giliran_dealer, tampilkan_hasil_akhir


# Membersihkan layar terminal
def bersihkan_layar():
    os.system('cls')


# Menampilkan judul program
def tampilkan_judul():
    print("=" * 40)
    print("BLACKJACK")
    print("=" * 40)


# Menampilkan aturan permainan
def tampilkan_aturan():
    bersihkan_layar()
    tampilkan_judul()
    print()
    print("ATURAN PERMAINAN")
    print("1. Tujuan: total kartu mendekati 21 tanpa melebihinya.")
    print("2. Kartu 2-10 bernilai sesuai angkanya, J/Q/K bernilai 10.")
    print("3. As (A) selalu bernilai 11 (tidak berubah menjadi 1).")
    print("4. Awal ronde: pemain dan dealer masing-masing 2 kartu.")
    print("   Salah satu kartu dealer tertutup.")
    print("5. Pemain memilih Hit (ambil kartu) atau Stand (berhenti).")
    print("6. Total > 21 disebut BUST dan langsung kalah.")
    print("7. Dealer wajib ambil kartu jika total < 17, berhenti jika >= 17.")
    print("8. Blackjack = 21 dengan 2 kartu pertama.")
    print("9. Tidak ada taruhan atau uang, hanya skor menang/kalah/seri.")
    print()
    input("Tekan Enter untuk kembali ke menu...")


# Membuat dictionary skor awal
def buat_skor_awal():
    return {"menang": 0, "kalah": 0, "seri": 0, "blackjack": 0}


# Menghitung total ronde yang sudah dimainkan
def total_ronde(skor):
    return skor["menang"] + skor["kalah"] + skor["seri"]


# Menghitung persentase kemenangan (0 jika belum ada ronde)
def persen_menang(skor):
    total = total_ronde(skor)
    if total == 0:
        return 0.0
    return skor["menang"] / total * 100


# Menampilkan papan skor
def tampilkan_skor(nama, skor):
    print()
    print("-" * 40)
    print("PAPAN SKOR -", nama)
    print("Menang\t\t:", skor["menang"])
    print("Kalah\t\t:", skor["kalah"])
    print("Seri\t\t:", skor["seri"])
    print("Blackjack\t:", skor["blackjack"])
    print("Total\t\t:", total_ronde(skor), "ronde")
    print("Menang %\t:", f"{persen_menang(skor):.1f}", "%")
    print("-" * 40)
    input("Tekan Enter untuk kembali ke menu...")


# Memainkan satu ronde, lalu memperbarui skor
def mainkan_ronde(nama, skor):
    dek = buat_dek()
    kocok(dek)
    bekas = []  # tempat kartu bekas, diperlukan oleh fungsi bagikan()
    tangan_pemain = bagikan(dek, bekas, 2)
    tangan_dealer = bagikan(dek, bekas, 2)

    bersihkan_layar()
    tampilkan_judul()
    print("\nRonde ke-", total_ronde(skor) + 1)

    if cek_blackjack(tangan_pemain) or cek_blackjack(tangan_dealer):
        # Ada Blackjack di awal: tidak perlu Hit/Stand, kartu dealer langsung dibuka
        print("\nAda BLACKJACK di awal ronde!")
        tampilkan_tangan_dealer(tangan_dealer, tertutup=False)
    else:
        tampilkan_tangan_dealer(tangan_dealer, tertutup=True)
        giliran_pemain(nama, tangan_pemain, dek, bekas)
        giliran_dealer(tangan_dealer, dek, bekas, pemain_bust=cek_bust(tangan_pemain))

    hasil = tampilkan_hasil_akhir(nama, tangan_pemain, tangan_dealer)
    skor[hasil] += 1
    if cek_blackjack(tangan_pemain):
        skor["blackjack"] += 1


# Bermain beberapa ronde sampai pemain memilih berhenti
def sesi_permainan(nama, skor):
    lanjut = True
    while lanjut:
        mainkan_ronde(nama, skor)
        tampilkan_skor(nama, skor)

        lagi = ""
        while lagi == "":
            jawaban = input("Main lagi? (Y/N): ")
            if jawaban in ("Y", "y"):
                lagi = "ya"
            elif jawaban in ("N", "n"):
                lagi = "tidak"
            else:
                print("Ketik Y atau N.")

        if lagi == "tidak":
            lanjut = False


# Menu utama program
def menu_utama():
    bersihkan_layar()
    tampilkan_judul()
    nama = input_nama_pemain()
    skor = buat_skor_awal()
    menu_sah = ("1", "2", "3", "4")

    jalan = True
    while jalan:
        bersihkan_layar()
        tampilkan_judul()
        print("\nHalo,", nama, "!\n")
        print("1. Main")
        print("2. Aturan Permainan")
        print("3. Lihat Skor Sekarang")
        print("4. Keluar")
        pilihan = input("\nPilih menu (1-4): ")

        if pilihan in menu_sah:
            match pilihan:
                case "1":
                    sesi_permainan(nama, skor)
                case "2":
                    tampilkan_aturan()
                case "3":
                    tampilkan_skor(nama, skor)
                case "4":
                    if total_ronde(skor) > 0:
                        tampilkan_skor(nama, skor)
                    print("Terima kasih sudah bermain!")
                    jalan = False
        else:
            input("Pilihan tidak valid. Tekan Enter untuk lanjut...")


# Program dimulai dari sini
menu_utama()