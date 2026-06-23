"""Produk Roti Manis (mewarisi ProdukRoti, mengimplementasi Mengembang)."""
from models.produk_roti import ProdukRoti
from interfaces.mengembang import Mengembang


class RotiManis(ProdukRoti, Mengembang):
    def pengadonan(self):
        print("Pengadonan   : menguleni adonan roti manis hingga kalis elastis.")

    def pengembangan(self):
        print("Pengembangan : proofing ~60 menit hingga mengembang 2x lipat.")

    def pemanggangan(self):
        print("Pemanggangan : memanggang pada suhu 180C selama 15 menit.")
