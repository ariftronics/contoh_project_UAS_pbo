"""Produk Croissant (mewarisi ProdukRoti, mengimplementasi Mengembang)."""
from models.produk_roti import ProdukRoti
from interfaces.mengembang import Mengembang


class Croissant(ProdukRoti, Mengembang):
    def pengadonan(self):
        print("Pengadonan   : membuat adonan + laminating butter (3x lipatan).")

    def pengembangan(self):
        print("Pengembangan : proofing croissant ~2 jam pada suhu ruang.")

    def pemanggangan(self):
        print("Pemanggangan : memanggang pada suhu 200C selama 18 menit.")
