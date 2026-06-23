# Lembar Kerja Peserta Didik (LKPD) — Proyek UAS PBO 2026
## Sistem Informasi Produksi dan Manajemen Produk Bakery (Hanari Bakery)

### Identitas Kelompok
| NIM | Nama |
|-----|------|
| K3525032 | Mahardika Yumna Waratmaja |
| K3525034 | Muhammad Nur Arif |
| K3525046 | Afrizal Affandi Ahmad |
| K3525052 | Awang Bintang M Lazuardii |
| K3525054 | Danang Rafli Juvianto |

---

## 1. Identifikasi Masalah Utama
**Input:**
- Data produk baru (nama, kode, resep/bahan baku, biaya produksi per-n pcs, harga jual per-n pcs).
- Pilihan jenis roti dan jumlah pcs yang akan diproduksi (kalkulator profit).
- Pilihan produk untuk simulasi proses produksi.

**Output:**
- Daftar produk bakery yang tersimpan di sistem.
- Estimasi profit berdasarkan jumlah produksi yang diinput.
- Simulasi teks langkah-langkah produksi (Pengadonan → Pengembangan → Pemanggangan → Topping) sesuai jenis produk.

**Kesimpulan masalah utama:** membangun program yang mampu (1) menyimpan & menampilkan data produk, (2) menghitung estimasi profit otomatis, dan (3) menampilkan simulasi tahapan produksi yang berbeda untuk tiap jenis produk.

---

## 2. Identifikasi Submasalah
- **Submasalah 1 (Manajemen Data):** Bagaimana memodelkan struktur data produk yang bervariasi namun memiliki kesamaan atribut, serta menyimpannya dalam list/sistem?
- **Submasalah 2 (Perhitungan Finansial):** Bagaimana menghitung estimasi profit secara dinamis dengan formula:
  `Profit = (jumlah_pcs x harga_jual) - ((jumlah_pcs / pcs_per_batch) x biaya_produksi)`
- **Submasalah 3 (Simulasi Alur Produksi):** Bagaimana menstandarisasi langkah produksi menggunakan interface/abstract method karena tidak semua roti mengalami pengembangan (proofing) dan topping?

---

## 3. Identifikasi Pola dalam Masalah
**Obyek utama:** ProdukBakery (roti).

**Sub-obyek:** Roti Manis, Croissant, Butter Cookies, Muffin (Butter Cookies & Muffin tergolong Kue Kering).

**Kesamaan atribut:** nama, kode, bahan baku & jumlah, biaya produksi, harga jual, pcs per batch.

**Kesamaan method:** pengadonan, pemanggangan, baking, packaging, labeling, tampilkan_info, estimasi_profit.

**Perbedaan (pola khusus):** pengembangan (roti manis, croissant, muffin) dan topping (butter cookies, muffin).

---

## 4. Identifikasi Abstraksi Submasalah
- **Abstract Superclass:** `ProdukRoti`
- **Subclasses:** `RotiManis`, `Croissant`, `KueKering` (perantara) → `ButterCookies`, `Muffin`

**Atribut superclass ProdukRoti:** nama, kode, bahan_baku, biaya_produksi, harga_jual, pcs_per_batch.

**Method superclass:**
- Abstrak: `pengadonan()`, `pemanggangan()`
- Konkret: `baking()`, `packaging()`, `labeling()`, `estimasi_profit()`, `hitung_bahan()`, `tampilkan_info()`

**Method khusus subclass:** `pengembangan()` (roti manis, croissant, muffin), `topping()` (butter cookies, muffin).

---

## 5. Merumuskan Alternatif Solusi Struktur Class (Interface)
Karena tidak semua produk memiliki proses yang sama, dibuat **interface** agar method khusus hanya dimiliki produk yang membutuhkannya:
- **`ProsesStandar`** → `baking()`, `packaging()`, `labeling()` (semua produk).
- **`Mengembang`** → `pengembangan()` (roti manis, croissant, muffin).
- **`BisaTopping`** → `topping()` (butter cookies, muffin).

---

## 6. Memutuskan Rancangan Solusi (Analisis SOLID)
- **S (Single Responsibility):** model, kalkulator, simulasi, dan menu dipisah ke modul masing-masing.
- **O (Open/Closed):** menambah produk baru (mis. Donat) cukup membuat subclass baru tanpa mengubah kode lama.
- **L (Liskov Substitution):** setiap subclass dapat menggantikan superclass karena mengimplementasi method abstrak dengan benar.
- **I (Interface Segregation):** interface dipecah kecil (ProsesStandar, Mengembang, BisaTopping) sehingga produk hanya mengimplementasi yang diperlukan.
- **D (Dependency Inversion):** modul simulasi bergantung pada abstraksi/interface (Mengembang, BisaTopping), bukan pada class konkret.

Rancangan dinilai sudah memenuhi prinsip SOLID.

---

## 7. Merancang Struktur Class
```
<<interface>> ProsesStandar : baking(), packaging(), labeling()
<<interface>> Mengembang    : pengembangan()
<<interface>> BisaTopping   : topping()

ProdukRoti (abstract, implements ProsesStandar)
  - nama, kode, bahan_baku, biaya_produksi, harga_jual, pcs_per_batch
  + pengadonan()* , pemanggangan()*   (abstrak)
  + baking(), packaging(), labeling()
  + estimasi_profit(), hitung_bahan(), tampilkan_info()

RotiManis  (ProdukRoti, Mengembang)
Croissant  (ProdukRoti, Mengembang)
KueKering  (ProdukRoti)  [perantara]
   ButterCookies (KueKering, BisaTopping)
   Muffin        (KueKering, BisaTopping, Mengembang)
```

---

## 8. Merancang Algoritma
```
MULAI
  buat daftar produk default
  ULANGI
    tampilkan menu (1-5)
    baca pilihan
    JIKA 1: input data produk -> tambah ke daftar
    JIKA 2: tampilkan semua produk
    JIKA 3: pilih produk -> input jumlah pcs -> hitung & tampilkan profit
    JIKA 4: pilih produk -> jalankan simulasi:
              pengadonan
              JIKA implement Mengembang: pengembangan
              pemanggangan
              JIKA implement BisaTopping: topping
              packaging, labeling
    JIKA 5: keluar
  SAMPAI pilih = 5
SELESAI
```

---

## 9. Menuliskan Kode Program
Kode program lengkap terlampir pada folder [`src/`](../src). Titik masuk: `src/main.py`.

---

## 10. Melakukan Debugging Kode Program
Debugging dilakukan dengan menjalankan `python src/main.py` dan memperbaiki error sintaks/logika (mis. validasi input angka menggunakan try-except agar program tidak crash saat input non-angka).

---

## 11. Menguji Kelayakan Program
Uji coba dilakukan untuk setiap menu menggunakan data sampel keempat produk. Hasil output (daftar produk, estimasi profit, simulasi produksi) sesuai harapan. Screenshot bukti uji coba disimpan di folder `screenshots/`.

Contoh: Roti Manis 24 pcs → biaya = (24/12)x35.000 = Rp70.000; pendapatan = 24x5.000 = Rp120.000; profit = Rp50.000.

---

## 12. Mengevaluasi Keefektifan Solusi
Program sudah efektif & memenuhi prinsip SOLID. Penambahan produk baru (mis. Donat) atau proses baru (mis. Glazing) dapat dilakukan dengan membuat subclass/interface baru tanpa mengubah kode inti.

**Kelemahan saat ini:**
- Data produk belum tersimpan permanen (hilang saat program ditutup).
- Pembuatan produk pada menu masih bergantung pada class konkret (dapat diperbaiki dengan pola Factory).

---

## 13. Menyusun Rencana Potensi Pengembangan
- Menambahkan penyimpanan data permanen (file JSON / database SQLite).
- Menerapkan pola Factory untuk pembuatan produk.
- Membuat antarmuka grafis (GUI) atau berbasis web.
- Menambahkan manajemen stok bahan baku & laporan penjualan.
- Menambahkan unit test otomatis.

---

## 14. Link Repository GitHub
https://github.com/ariftronics/contoh_project_UAS_pbo
