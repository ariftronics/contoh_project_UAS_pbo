"""Antarmuka menu CLI program Hanari Bakery."""
from data.produk_default import buat_produk_default
from services.kalkulator_profit import tampilkan_estimasi_profit
from services.simulasi_produksi import jalankan_simulasi
from models.roti_manis import RotiManis
from models.croissant import Croissant
from models.butter_cookies import ButterCookies
from models.muffin import Muffin

JENIS_PRODUK = {
    "1": ("Roti Manis", RotiManis),
    "2": ("Croissant", Croissant),
    "3": ("Butter Cookies", ButterCookies),
    "4": ("Muffin", Muffin),
}


def input_angka(pesan):
    """Membaca input angka dengan validasi sederhana."""
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("  Input harus berupa angka. Coba lagi.")


def tambah_produk(produk_list):
    print("\n-- Tambah Produk Baru --")
    print("Jenis: 1.Roti Manis  2.Croissant  3.Butter Cookies  4.Muffin")
    jenis = input("Pilih jenis (1-4): ").strip()
    if jenis not in JENIS_PRODUK:
        print("Jenis tidak valid.")
        return
    nama = input("Nama produk: ").strip()
    kode = input("Kode produk: ").strip()
    biaya = input_angka("Biaya produksi per batch (Rp): ")
    harga = input_angka("Harga jual per pcs (Rp): ")
    pcs = input_angka("Jumlah pcs per batch: ")
    bahan = {}
    n = input_angka("Jumlah jenis bahan baku: ")
    for i in range(n):
        print(f" Bahan #{i + 1}")
        b = input("   Nama bahan: ").strip()
        j = input("   Jumlah: ").strip()
        s = input("   Satuan: ").strip()
        bahan[b] = (j, s)
    _, kelas = JENIS_PRODUK[jenis]
    produk_list.append(kelas(nama, kode, bahan, biaya, harga, pcs))
    print(f"Produk '{nama}' berhasil ditambahkan!")


def pilih_produk(produk_list):
    if not produk_list:
        print("Belum ada produk.")
        return None
    print("\nDaftar produk:")
    for i, p in enumerate(produk_list, 1):
        print(f"  {i}. {p.nama} ({p.kode})")
    idx = input_angka("Pilih nomor produk: ") - 1
    if 0 <= idx < len(produk_list):
        return produk_list[idx]
    print("Nomor produk tidak valid.")
    return None


def menu():
    produk_list = buat_produk_default()
    while True:
        print("\n" + "=" * 47)
        print("   HANARI BAKERY - SISTEM PRODUKSI & PROFIT")
        print("=" * 47)
        print("1. Tambah produk baru")
        print("2. Tampilkan semua produk")
        print("3. Kalkulator estimasi profit")
        print("4. Simulasi proses produksi")
        print("5. Keluar")
        pilih = input("Pilih menu (1-5): ").strip()

        if pilih == "1":
            tambah_produk(produk_list)
        elif pilih == "2":
            print("\n== Daftar Semua Produk ==")
            for p in produk_list:
                p.tampilkan_info()
        elif pilih == "3":
            p = pilih_produk(produk_list)
            if p:
                jml = input_angka("Jumlah pcs yang akan diproduksi: ")
                tampilkan_estimasi_profit(p, jml)
        elif pilih == "4":
            p = pilih_produk(produk_list)
            if p:
                jalankan_simulasi(p)
        elif pilih == "5":
            print("Terima kasih telah menggunakan sistem Hanari Bakery!")
            break
        else:
            print("Menu tidak valid. Pilih angka 1-5.")
