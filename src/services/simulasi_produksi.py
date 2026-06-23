"""Logika simulasi proses produksi sesuai jenis produk.

Menggunakan isinstance terhadap interface untuk menentukan proses yang dijalani:
- Pengembangan: hanya produk yang implement Mengembang.
- Topping: hanya produk yang implement BisaTopping.
"""
from interfaces.mengembang import Mengembang
from interfaces.bisa_topping import BisaTopping


def jalankan_simulasi(produk):
    """Menjalankan simulasi tahapan produksi untuk satu produk."""
    print(f"\n=== Simulasi Proses Produksi: {produk.nama} ===")
    produk.pengadonan()
    if isinstance(produk, Mengembang):
        produk.pengembangan()
    produk.pemanggangan()
    if isinstance(produk, BisaTopping):
        produk.topping()
    produk.packaging()
    produk.labeling()
    print("=== Produksi selesai ===")
