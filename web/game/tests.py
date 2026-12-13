# =============================================================================
# BAGIAN TUGAS : Cantika Nurul Latifah (C050425038)
# FILE         : web/game/tests.py
# DESKRIPSI    : Unit test logika permainan (A+A=22 bust, Blackjack vs Blackjack,
#                dealer bust, pemain bust, seri, format_pesan_hasil, skor) serta
#                pengujian integrasi alur view Django.
# =============================================================================

from django.test import TestCase
from django.urls import reverse

from .dealer import giliran_dealer, ringkasan_hasil_akhir
from .kartu import buat_dek, dari_session, ke_session
from .logika import (
    cek_blackjack,
    cek_bust,
    format_pesan_hasil,
    hitung_nilai_tangan,
    tentukan_pemenang,
)
from .pemain import aksi_hit, validasi_nama
from .skor import buat_skor_awal, catat_skor, persen_menang, total_ronde


class LogikaBlackjackTests(TestCase):
    """Pengujian aturan logika.py milik Cantika."""

    def test_dua_kartu_as_bernilai_22_dan_bust(self):
        """A + A = 22 (Bust) karena As selalu bernilai 11."""
        tangan = [("A", "♠"), ("A", "♥")]
        self.assertEqual(hitung_nilai_tangan(tangan), 22)
        self.assertTrue(cek_bust(tangan))
        self.assertFalse(cek_blackjack(tangan))

    def test_blackjack_vs_blackjack_hasilnya_seri(self):
        """Pemain Blackjack vs Dealer Blackjack -> seri."""
        pemain = [("A", "♠"), ("K", "♥")]
        dealer = [("10", "♦"), ("A", "♣")]
        self.assertTrue(cek_blackjack(pemain))
        self.assertTrue(cek_blackjack(dealer))
        self.assertEqual(tentukan_pemenang(pemain, dealer), "seri")
        self.assertIn("SERI", format_pesan_hasil(pemain, dealer))

    def test_blackjack_mengalahkan_21_tiga_kartu(self):
        """Blackjack (2 kartu = 21) menang melawan 21 dari 3 kartu."""
        pemain = [("A", "♠"), ("Q", "♦")]
        dealer = [("7", "♠"), ("7", "♥"), ("7", "♣")]
        self.assertEqual(tentukan_pemenang(pemain, dealer), "menang")
        self.assertIn("BLACKJACK", format_pesan_hasil(pemain, dealer))

    def test_pemain_bust_langsung_kalah(self):
        """Pemain bust langsung kalah meskipun dealer juga tinggi."""
        pemain = [("K", "♠"), ("9", "♥"), ("5", "♦")]  # 24
        dealer = [("10", "♣"), ("7", "♠")]  # 17
        self.assertEqual(tentukan_pemenang(pemain, dealer), "kalah")
        self.assertIn("BUST", format_pesan_hasil(pemain, dealer))

    def test_dealer_bust_pemain_menang(self):
        """Dealer bust (> 21) ketika pemain tidak bust -> pemain menang."""
        pemain = [("10", "♠"), ("8", "♥")]  # 18
        dealer = [("10", "♣"), ("6", "♦"), ("9", "♠")]  # 25
        self.assertEqual(tentukan_pemenang(pemain, dealer), "menang")
        self.assertIn("Dealer BUST", format_pesan_hasil(pemain, dealer))

    def test_seri_nilai_biasa_dan_perbandingan_nilai(self):
        """Nilai sama -> seri; nilai lebih besar -> menang; lebih kecil -> kalah."""
        self.assertEqual(
            tentukan_pemenang([("10", "♠"), ("8", "♥")], [("9", "♣"), ("9", "♦")]),
            "seri",
        )
        self.assertEqual(
            tentukan_pemenang([("10", "♠"), ("9", "♥")], [("10", "♣"), ("8", "♦")]),
            "menang",
        )
        self.assertEqual(
            tentukan_pemenang([("10", "♠"), ("7", "♥")], [("10", "♣"), ("8", "♦")]),
            "kalah",
        )


class SkorKartuPemainDealerTests(TestCase):
    """Pengujian modul skor.py, kartu.py, pemain.py, dan dealer.py."""

    def test_pencatatan_skor_dan_persentase(self):
        skor = buat_skor_awal()
        self.assertEqual(total_ronde(skor), 0)
        self.assertEqual(persen_menang(skor), 0.0)

        skor = catat_skor(skor, "menang", blackjack=True)
        skor = catat_skor(skor, "kalah", blackjack=False)
        self.assertEqual(total_ronde(skor), 2)
        self.assertEqual(skor["blackjack"], 1)
        self.assertAlmostEqual(persen_menang(skor), 50.0)

    def test_serialisasi_kartu_ke_session_dan_dari_session(self):
        dek = buat_dek()
        self.assertEqual(len(dek), 52)
        contoh = [("K", "♠"), ("A", "♥")]
        data_json = ke_session(contoh)
        self.assertEqual(data_json, [["K", "♠"], ["A", "♥"]])
        kembali = dari_session(data_json)
        self.assertEqual(kembali, contoh)
        self.assertIsInstance(kembali[0], tuple)
        self.assertEqual(hitung_nilai_tangan(kembali), 21)

    def test_validasi_nama_dan_auto_stand_21(self):
        nama, err = validasi_nama("  Budi   Santoso ")
        self.assertEqual(nama, "Budi Santoso")
        self.assertIsNone(err)

        nama_kosong, err_kosong = validasi_nama("   ")
        self.assertIsNone(nama_kosong)
        self.assertIsNotNone(err_kosong)

        nama_angka, err_angka = validasi_nama("Budi123")
        self.assertIsNone(nama_angka)
        self.assertIsNotNone(err_angka)

        # Auto-stand saat Hit mencapai total tepat 21
        tangan = [("10", "♠"), ("6", "♥")]
        dek = [("5", "♦")]
        hasil_hit = aksi_hit(tangan, dek, [])
        self.assertEqual(hasil_hit["total"], 21)
        self.assertTrue(hasil_hit["auto_stand"])
        self.assertFalse(hasil_hit["bust"])

    def test_giliran_dealer_aturan_17_dan_pemain_bust(self):
        # Jika pemain bust, dealer tidak mengambil kartu baru walau total < 17
        dealer_awal = [("5", "♠"), ("7", "♥")]  # 12
        dek = [("10", "♣")]
        hasil_saat_bust = giliran_dealer(list(dealer_awal), dek, [], pemain_bust=True)
        self.assertEqual(len(hasil_saat_bust), 2)
        self.assertEqual(len(dek), 1)

        # Jika pemain tidak bust dan dealer < 17, dealer wajib ambil kartu
        hasil_normal = giliran_dealer(list(dealer_awal), dek, [], pemain_bust=False)
        self.assertEqual(len(hasil_normal), 3)
        self.assertEqual(hitung_nilai_tangan(hasil_normal), 22)

        ringkasan = ringkasan_hasil_akhir("Budi", [("10", "♠"), ("8", "♦")], hasil_normal)
        self.assertEqual(ringkasan["pemenang"], "menang")
        self.assertIn("Dealer BUST", ringkasan["pesan_hasil"])


class AlurWebDjangoTests(TestCase):
    """Pengujian alur request/response seluruh halaman web Blackjack."""

    def test_halaman_menu_aturan_mulai_dan_skor_dapat_diakses(self):
        for nama_url in ("menu", "aturan", "mulai", "papan_skor"):
            resp = self.client.get(reverse(nama_url))
            self.assertEqual(resp.status_code, 200)

    def test_satu_ronde_penuh_dan_skor_tidak_dobel_saat_refresh(self):
        # 1. Mulai permainan dengan input nama
        resp_mulai = self.client.post(reverse("mulai"), {"nama": "Idhafi"})
        self.assertEqual(resp_mulai.status_code, 302)

        # Paksa state terkontrol di session untuk menguji Stand -> Dealer -> Hasil
        sesi = self.client.session
        sesi["nama"] = "Idhafi"
        sesi["skor"] = buat_skor_awal()
        sesi["dek"] = ke_session([("5", "♣"), ("9", "♦")])
        sesi["bekas"] = []
        sesi["tangan_pemain"] = ke_session([("10", "♠"), ("9", "♥")])  # 19
        sesi["tangan_dealer"] = ke_session([("10", "♦"), ("8", "♣")])  # 18
        sesi["ronde_aktif"] = True
        sesi["ronde_selesai"] = False
        sesi["blackjack_awal"] = False
        sesi["skor_dicatat"] = False
        sesi.save()

        # 2. Buka meja permainan (kartu kedua dealer tertutup)
        resp_meja = self.client.get(reverse("meja"))
        self.assertEqual(resp_meja.status_code, 200)
        self.assertContains(resp_meja, "[??]")

        # 3. Pemain memilih Stand -> redirect ke dealer -> redirect ke hasil
        resp_stand = self.client.post(reverse("stand"), follow=True)
        self.assertEqual(resp_stand.status_code, 200)
        self.assertContains(resp_stand, "Kamu menang")

        # 4. Pastikan skor tercatat tepat 1 kali walau halaman hasil di-refresh
        self.assertEqual(self.client.session["skor"]["menang"], 1)
        self.client.get(reverse("hasil"))
        self.assertEqual(self.client.session["skor"]["menang"], 1)