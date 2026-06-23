# 🍞 Hanari Bakery — Sistem Informasi Produksi dan Manajemen Produk Bakery

Proyek **UAS Pemrograman Berorientasi Objek (PBO) 2026** berbasis Python untuk mengelola data produk, menghitung estimasi profit, dan mensimulasikan proses produksi pada toko roti **Hanari Bakery**.

Proyek ini menerapkan **Computational Thinking** dan prinsip **OOP**: *Abstraksi*, *Inheritance*, dan *Interface*.

---

## 👥 Identitas Kelompok

| NIM | Nama | Peran |
|-----|------|-------|
| K3525034 | Muhammad Nur Arif | Ketua Tim & Repository Manager |
| K3525054 | Danang Rafli Juvianto | Core Developer 1 (Kelas & Inheritance) |
| K3525032 | Mahardika Yumna Waratmaja | Core Developer 2 (Interface & Logika) |
| K3525046 | Afrizal Affandi Ahmad | UML & Dokumentasi |
| K3525052 | Awang Bintang M Lazuardii | UI Menu & QA/Testing |

---

## 🥐 Jenis Produk

| Produk | Kategori | Proses Produksi |
|--------|----------|-----------------|
| Roti Manis | Roti | Pengadonan → Pengembangan → Pemanggangan |
| Croissant | Roti | Pengadonan → Pengembangan → Pemanggangan |
| Butter Cookies | Kue Kering | Pengadonan → Pemanggangan → Topping |
| Muffin | Kue Kering | Pengadonan → Pengembangan → Pemanggangan → Topping |

> Proses **Pengembangan** hanya ada pada roti manis, croissant, dan muffin. Proses **Topping** hanya ada pada produk kue kering (butter cookies & muffin).

---

## ⚙️ Fitur Program

1. **Tambah Produk Baru** — input nama, kode, bahan baku, biaya, dan harga.
2. **Tampilkan Semua Produk** — menampilkan daftar produk beserta detailnya.
3. **Kalkulator Estimasi Profit** — pilih jenis roti & jumlah pcs, sistem menghitung estimasi profit.
4. **Simulasi Proses Produksi** — menampilkan tahapan produksi sesuai jenis produk.

---

## 🧩 Penerapan Konsep OOP

- **Abstraksi** — kelas induk abstrak `ProdukRoti` sebagai cetakan umum semua produk.
- **Inheritance** — `RotiManis`, `Croissant`, `ButterCookies`, `Muffin` mewarisi `ProdukRoti` (dengan kelas perantara `KueKering`).
- **Interface** — `ProsesStandar` (baking, packaging, labeling), `Mengembang` (pengembangan), `BisaTopping` (topping).

---

## 📂 Struktur Direktori

```
contoh_project_UAS_pbo/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── main.py
│   ├── interfaces/        # proses_standar, mengembang, bisa_topping
│   ├── models/            # produk_roti + produk-produk
│   ├── services/          # kalkulator_profit, simulasi_produksi
│   ├── ui/                # menu CLI
│   └── data/              # produk_default
├── docs/                  # laporan + LKPD + data resep
└── screenshots/           # bukti uji coba (tambahkan manual)
```

---

## 🚀 Cara Menjalankan

1. Pastikan **Python 3.8+** terpasang.
2. Clone repository:
   ```bash
   git clone https://github.com/ariftronics/contoh_project_UAS_pbo.git
   cd contoh_project_UAS_pbo
   ```
3. Jalankan program:
   ```bash
   python src/main.py
   ```

---

## 🌿 Workflow GitHub

1. Bekerja di branch masing-masing (jangan langsung ke `main`).
2. Commit dengan pesan jelas, lalu push.
3. Buka **Pull Request** → di-review oleh Arif → merge ke `main`.

---

## 📄 Dokumentasi

- Jawaban LKPD (14 langkah SCL): [`docs/LKPD.md`](docs/LKPD.md)
- Laporan proyek: [`docs/laporan.md`](docs/laporan.md)
- Data resep & bahan baku: [`docs/data_resep.md`](docs/data_resep.md)
- Diagram class UML: tambahkan ke `docs/` (dibuat dengan diagram.io).
- Screenshot uji coba: tambahkan ke `screenshots/`.

---

© 2026 Tim Hanari Bakery — Tugas UAS Pemrograman Berorientasi Objek.
