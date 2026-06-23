"""Kelas abstrak induk untuk semua produk bakery (penerapan ABSTRAKSI)."""
from abc import abstractmethod

from interfaces.proses_standar import ProsesStandar


class ProdukRoti(ProsesStandar):
    """Abstract superclass. Mewarisi interface ProsesStandar.

    Menampung atribut & method yang sama untuk semua produk.
    """

    def __init__(self, nama, kode, bahan_baku, biaya_produksi,
                 harga_jual, pcs_per_batch):
        self.nama = nama
        self.kode = kode
        self.bahan_baku = bahan_baku            # dict {nama: (jumlah, satuan)}
        self.biaya_produksi = biaya_produksi    # biaya per batch (n pcs)
        self.harga_jual = harga_jual            # harga jual per pcs
        self.pcs_per_batch = pcs_per_batch      # jumlah pcs per batch/resep

    # ---- method abstrak: WAJIB diimplementasi tiap subclass ----
    @abstractmethod
    def pengadonan(self):
        """Proses pengadonan (berbeda untuk tiap produk)."""
        ...

    @abstractmethod
    def pemanggangan(self):
        """Proses pemanggangan (berbeda untuk tiap produk)."""
        ...

    # ---- implementasi interface ProsesStandar (umum semua produk) ----
    def baking(self):
        print(f"[{self.kode}] Baking   : memanggang {self.nama} di oven.")

    def packaging(self):
        print(f"[{self.kode}] Packaging: mengemas {self.nama}.")

    def labeling(self):
        print(f"[{self.kode}] Labeling : {self.nama} - Rp{self.harga_jual:,}/pcs.")

    # ---- method umum ----
    def hitung_bahan(self, jumlah_pcs):
        """Menghitung kebutuhan bahan baku untuk sejumlah pcs tertentu."""
        faktor = jumlah_pcs / self.pcs_per_batch
        return {
            nama: (round(float(jml) * faktor, 2), sat)
            for nama, (jml, sat) in self.bahan_baku.items()
        }

    def estimasi_profit(self, jumlah_pcs):
        """Mengembalikan tuple (total_biaya, total_pendapatan, profit)."""
        batch = jumlah_pcs / self.pcs_per_batch
        total_biaya = batch * self.biaya_produksi
        total_pendapatan = jumlah_pcs * self.harga_jual
        profit = total_pendapatan - total_biaya
        return total_biaya, total_pendapatan, profit

    def tampilkan_info(self):
        print(f"\nNama  : {self.nama}")
        print(f"Kode  : {self.kode}")
        print(f"Batch : {self.pcs_per_batch} pcs")
        print(f"Biaya : Rp{self.biaya_produksi:,} / batch")
        print(f"Harga : Rp{self.harga_jual:,} / pcs")
        print("Bahan baku:")
        for nama, (jml, sat) in self.bahan_baku.items():
            print(f"  - {nama}: {jml} {sat}")
