"""Produk Butter Cookies (mewarisi KueKering, mengimplementasi BisaTopping)."""
from models.kue_kering import KueKering
from interfaces.bisa_topping import BisaTopping


class ButterCookies(KueKering, BisaTopping):
    def pengadonan(self):
        print("Pengadonan   : mengocok butter + gula lalu campur tepung.")

    def pemanggangan(self):
        print("Pemanggangan : memanggang pada suhu 150C selama 20 menit.")

    def topping(self):
        print("Topping      : menambahkan choco chips / kacang di atas cookies.")
