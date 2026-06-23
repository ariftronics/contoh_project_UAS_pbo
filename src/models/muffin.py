"""Produk Muffin (mewarisi KueKering, mengimplementasi BisaTopping & Mengembang)."""
from models.kue_kering import KueKering
from interfaces.bisa_topping import BisaTopping
from interfaces.mengembang import Mengembang


class Muffin(KueKering, BisaTopping, Mengembang):
    def pengadonan(self):
        print("Pengadonan   : mencampur bahan basah & kering muffin.")

    def pengembangan(self):
        print("Pengembangan : mendiamkan adonan agar baking powder aktif.")

    def pemanggangan(self):
        print("Pemanggangan : memanggang pada suhu 180C selama 25 menit.")

    def topping(self):
        print("Topping      : memberi streusel / blueberry di atas muffin.")
