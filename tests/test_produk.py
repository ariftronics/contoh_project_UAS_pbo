"""Unit test sederhana untuk model produk Hanari Bakery.

Jalankan dari root repository:
    python -m unittest tests.test_produk
atau:
    python tests/test_produk.py
"""
import os
import sys
import unittest

# Tambahkan folder src ke path agar modul bisa di-import
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from models.roti_manis import RotiManis          # noqa: E402
from models.croissant import Croissant            # noqa: E402
from models.muffin import Muffin                   # noqa: E402
from models.butter_cookies import ButterCookies    # noqa: E402
from interfaces.mengembang import Mengembang        # noqa: E402
from interfaces.bisa_topping import BisaTopping     # noqa: E402


class TestProduk(unittest.TestCase):
    def setUp(self):
        self.roti = RotiManis(
            "Roti Manis", "RM-01", {"Tepung": (500, "gr")},
            biaya_produksi=35000, harga_jual=5000, pcs_per_batch=12)

    def test_estimasi_profit(self):
        # 24 pcs = 2 batch -> biaya 70.000, pendapatan 120.000, profit 50.000
        biaya, pendapatan, profit = self.roti.estimasi_profit(24)
        self.assertEqual(biaya, 70000)
        self.assertEqual(pendapatan, 120000)
        self.assertEqual(profit, 50000)

    def test_roti_manis_mengembang(self):
        self.assertIsInstance(self.roti, Mengembang)
        self.assertNotIsInstance(self.roti, BisaTopping)

    def test_muffin_topping_dan_mengembang(self):
        muffin = Muffin("Muffin", "MF-01", {}, 30000, 6000, 12)
        self.assertIsInstance(muffin, BisaTopping)
        self.assertIsInstance(muffin, Mengembang)

    def test_butter_cookies_topping_saja(self):
        bc = ButterCookies("Butter Cookies", "BC-01", {}, 40000, 2000, 30)
        self.assertIsInstance(bc, BisaTopping)
        self.assertNotIsInstance(bc, Mengembang)

    def test_croissant_mengembang(self):
        cr = Croissant("Croissant", "CR-01", {}, 60000, 12000, 8)
        self.assertIsInstance(cr, Mengembang)
        self.assertNotIsInstance(cr, BisaTopping)


if __name__ == "__main__":
    unittest.main()
