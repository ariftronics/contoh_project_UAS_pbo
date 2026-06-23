# Data Resep & Bahan Baku — Hanari Bakery

Dokumen ini berisi data resep tiap produk yang digunakan pada `src/data/produk_default.py`.
Resep merupakan referensi umum dari berbagai sumber di internet yang disesuaikan ke skala produksi per *batch*.
Nilai **biaya produksi** dan **harga jual** ditentukan sendiri oleh kelompok sesuai ketentuan soal.

> Catatan: `pcs/batch` = jumlah produk jadi yang dihasilkan dari satu resep.

## Ringkasan Produk

| Produk | Kode | Kategori | Pcs/Batch | Biaya/Batch (Rp) | Harga/pcs (Rp) | Proses Khusus |
|---|---|---|---:|---:|---:|---|
| Roti Manis | RM-01 | Roti | 12 | 35.000 | 5.000 | Pengembangan |
| Croissant | CR-01 | Roti | 8 | 60.000 | 12.000 | Pengembangan |
| Butter Cookies | BC-01 | Kue Kering | 30 | 40.000 | 2.000 | Topping |
| Muffin | MF-01 | Kue Kering | 12 | 30.000 | 6.000 | Pengembangan + Topping |

---

## 1. Roti Manis (RM-01) — 12 pcs / batch

| Bahan Baku | Jumlah | Satuan |
|---|---:|---|
| Tepung protein tinggi | 500 | gr |
| Gula | 100 | gr |
| Ragi instan | 11 | gr |
| Telur | 2 | butir |
| Mentega | 75 | gr |
| Susu cair | 200 | ml |
| Garam | 5 | gr |

## 2. Croissant (CR-01) — 8 pcs / batch

| Bahan Baku | Jumlah | Satuan |
|---|---:|---|
| Tepung protein tinggi | 500 | gr |
| Butter | 250 | gr |
| Ragi instan | 10 | gr |
| Gula | 50 | gr |
| Susu cair | 250 | ml |
| Garam | 10 | gr |

## 3. Butter Cookies (BC-01) — 30 pcs / batch

| Bahan Baku | Jumlah | Satuan |
|---|---:|---|
| Tepung terigu | 250 | gr |
| Butter | 200 | gr |
| Gula halus | 100 | gr |
| Telur | 1 | butir |
| Vanila | 5 | gr |

## 4. Muffin (MF-01) — 12 pcs / batch

| Bahan Baku | Jumlah | Satuan |
|---|---:|---|
| Tepung terigu | 250 | gr |
| Gula | 150 | gr |
| Telur | 2 | butir |
| Susu cair | 120 | ml |
| Baking powder | 10 | gr |
| Butter | 100 | gr |

---

## Contoh Perhitungan Profit per Batch

Rumus yang dipakai program (`estimasi_profit`):

```
Total Biaya     = (jumlah_pcs / pcs_per_batch) * biaya_produksi
Total Pendapatan = jumlah_pcs * harga_jual
Profit          = Total Pendapatan - Total Biaya
```

| Produk | Produksi (pcs) | Total Biaya (Rp) | Total Pendapatan (Rp) | Profit (Rp) |
|---|---:|---:|---:|---:|
| Roti Manis | 12 | 35.000 | 60.000 | 25.000 |
| Croissant | 8 | 60.000 | 96.000 | 36.000 |
| Butter Cookies | 30 | 40.000 | 60.000 | 20.000 |
| Muffin | 12 | 30.000 | 72.000 | 42.000 |
