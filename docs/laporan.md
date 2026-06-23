# Laporan Proyek — Sistem Informasi Produksi dan Manajemen Produk Bakery

## Hanari Bakery | UAS Pemrograman Berorientasi Objek 2026

## 1. Latar Belakang
Hanari Bakery adalah toko roti yang memproduksi berbagai produk (roti manis, croissant, butter cookies, muffin). Pemilik toko membutuhkan sistem untuk mengelola data produk, menghitung estimasi profit, dan memantau proses produksi. Karena pengelolaan manual rawan salah hitung, dibangun sebuah sistem berbasis Python dengan prinsip OOP.

## 2. Tujuan
- Menerapkan computational thinking untuk menyelesaikan masalah.
- Menerapkan abstraksi, inheritance, dan interface.
- Membangun program menu yang dapat menambah/menampilkan produk, menghitung profit, dan mensimulasikan produksi.

## 3. Penerapan Konsep OOP
- **Abstraksi:** `ProdukRoti` sebagai kelas abstrak induk yang menampung atribut & method umum.
- **Inheritance:** `RotiManis`, `Croissant`, `ButterCookies`, `Muffin` mewarisi `ProdukRoti` (dengan kelas perantara `KueKering`).
- **Interface:** `ProsesStandar` (baking, packaging, labeling), `Mengembang` (pengembangan), `BisaTopping` (topping).

## 4. Arsitektur Program
- `src/interfaces/` — definisi interface.
- `src/models/` — kelas produk.
- `src/services/` — kalkulator profit & simulasi produksi.
- `src/ui/` — menu CLI.
- `src/data/` — data produk default.
- `src/main.py` — titik masuk program.

## 5. Rumus Estimasi Profit
```
Total Biaya     = (jumlah_pcs / pcs_per_batch) x biaya_produksi
Total Pendapatan = jumlah_pcs x harga_jual
Profit          = Total Pendapatan - Total Biaya
```

## 6. Pengujian
Lihat folder `screenshots/` untuk bukti uji coba tiap menu (tambah produk, tampilkan produk, kalkulator profit, simulasi produksi).

## 7. Kesimpulan
Program berhasil memenuhi kebutuhan output: manajemen produk, estimasi profit, dan simulasi produksi, dengan desain OOP yang clean dan mudah dikembangkan.
