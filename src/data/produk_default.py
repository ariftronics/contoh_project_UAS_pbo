"""Data produk default Hanari Bakery (referensi resep dari internet).

Biaya & harga ditentukan sendiri sesuai ketentuan soal.
"""
from models.roti_manis import RotiManis
from models.croissant import Croissant
from models.butter_cookies import ButterCookies
from models.muffin import Muffin


def buat_produk_default():
    """Mengembalikan list produk default yang sudah terisi."""
    return [
        RotiManis(
            "Roti Manis", "RM-01",
            {"Tepung protein tinggi": (500, "gr"), "Gula": (100, "gr"),
             "Ragi instan": (11, "gr"), "Telur": (2, "butir"),
             "Mentega": (75, "gr"), "Susu cair": (200, "ml"),
             "Garam": (5, "gr")},
            biaya_produksi=35000, harga_jual=5000, pcs_per_batch=12),
        Croissant(
            "Croissant", "CR-01",
            {"Tepung protein tinggi": (500, "gr"), "Butter": (250, "gr"),
             "Ragi instan": (10, "gr"), "Gula": (50, "gr"),
             "Susu cair": (250, "ml"), "Garam": (10, "gr")},
            biaya_produksi=60000, harga_jual=12000, pcs_per_batch=8),
        ButterCookies(
            "Butter Cookies", "BC-01",
            {"Tepung terigu": (250, "gr"), "Butter": (200, "gr"),
             "Gula halus": (100, "gr"), "Telur": (1, "butir"),
             "Vanila": (5, "gr")},
            biaya_produksi=40000, harga_jual=2000, pcs_per_batch=30),
        Muffin(
            "Muffin", "MF-01",
            {"Tepung terigu": (250, "gr"), "Gula": (150, "gr"),
             "Telur": (2, "butir"), "Susu cair": (120, "ml"),
             "Baking powder": (10, "gr"), "Butter": (100, "gr")},
            biaya_produksi=30000, harga_jual=6000, pcs_per_batch=12),
    ]
