# Laporan Proyek UAS PBO 2026
## Sistem Informasi Produksi dan Manajemen Produk Bakery — "Hanari Bakery"

**Kelompok:**

| NIM | Nama | Peran |
|---|---|---|
| K3525034 | Muhammad Nur Arif | Ketua Tim & Repository Manager |
| K3525032 | Mahardika Yumna Waratmaja | Interface & Logika Bisnis |
| K3525054 | Danang Rafli Juvianto | Kelas Produk (Models) |
| K3525046 | Afrizal Affandi Ahmad | UML & Dokumentasi |
| K3525052 | Awang Bintang M Lazuardii | UI Menu & Pengujian |

---

## 1. Latar Belakang

Hanari Bakery adalah usaha bakery yang memproduksi berbagai jenis produk roti dan kue kering.
Seiring bertambahnya variasi produk, pengelolaan data produk, perhitungan biaya, serta estimasi keuntungan
menjadi sulit bila dilakukan secara manual. Oleh karena itu dibutuhkan sebuah sistem informasi
yang mampu mengelola data produk, mensimulasikan proses produksi, dan menghitung estimasi profit
secara otomatis.

Sistem ini dibangun menggunakan bahasa **Python** dengan pendekatan **Pemrograman Berorientasi Objek (PBO)**
untuk menunjukkan penerapan konsep **abstraksi, inheritance, dan interface**.

## 2. Tujuan

1. Mengelola data produk bakery (tambah produk & menampilkan seluruh produk).
2. Menghitung estimasi profit tiap produk berdasarkan biaya produksi dan harga jual.
3. Mensimulasikan tahapan proses produksi sesuai karakteristik tiap produk.
4. Menerapkan konsep OOP: abstraksi, inheritance (pewarisan), dan interface.

## 3. Deskripsi Sistem

Program berjalan berbasis menu (CLI) dengan fitur:

1. **Tambah produk baru** — menambahkan produk beserta bahan baku, biaya, dan harga.
2. **Tampilkan semua produk** — menampilkan seluruh data produk.
3. **Kalkulator estimasi profit** — menghitung biaya, pendapatan, dan profit.
4. **Simulasi proses produksi** — menampilkan tahapan produksi sesuai jenis produk.
5. **Keluar**.

Terdapat 4 produk yang dimodelkan: **Roti Manis, Croissant, Butter Cookies, dan Muffin**.

## 4. Desain OOP

### 4.1 Abstraksi
- `ProdukRoti` adalah **kelas abstrak** (superclass) yang menampung atribut & method umum semua produk.
- Method `pengadonan()` dan `pemanggangan()` bersifat **abstrak** (wajib di-*override* tiap produk).
- `KueKering` adalah kelas abstrak perantara untuk produk kue kering.

### 4.2 Inheritance (Pewarisan)
```
ProdukRoti (abstract)
├── RotiManis
├── Croissant
└── KueKering (abstract)
    ├── ButterCookies
    └── Muffin
```

### 4.3 Interface
| Interface | Method | Diterapkan pada |
|---|---|---|
| `ProsesStandar` | baking(), packaging(), labeling() | Semua produk |
| `Mengembang` | pengembangan() | Roti Manis, Croissant, Muffin |
| `BisaTopping` | topping() | Butter Cookies, Muffin |

Pemanggilan proses khusus (pengembangan/topping) ditentukan saat *runtime* menggunakan
`isinstance()` terhadap interface, sehingga hanya produk yang sesuai yang menjalankan proses tersebut.

## 5. Diagram Class UML

File gambar: `docs/uml_class_diagram.png` (dibuat dengan diagram.io / draw.io).

Untuk mempermudah pembuatan ulang diagram, berikut sumbernya:

### 5.1 Versi Mermaid
```mermaid
classDiagram
    class ProsesStandar {
        <<interface>>
        +baking()
        +packaging()
        +labeling()
    }
    class Mengembang {
        <<interface>>
        +pengembangan()
    }
    class BisaTopping {
        <<interface>>
        +topping()
    }
    class ProdukRoti {
        <<abstract>>
        -nama
        -kode
        -bahan_baku
        -biaya_produksi
        -harga_jual
        -pcs_per_batch
        +pengadonan()*
        +pemanggangan()*
        +baking()
        +packaging()
        +labeling()
        +hitung_bahan()
        +estimasi_profit()
        +tampilkan_info()
    }
    class KueKering {
        <<abstract>>
    }
    class RotiManis {
        +pengadonan()
        +pengembangan()
        +pemanggangan()
    }
    class Croissant {
        +pengadonan()
        +pengembangan()
        +pemanggangan()
    }
    class ButterCookies {
        +pengadonan()
        +pemanggangan()
        +topping()
    }
    class Muffin {
        +pengadonan()
        +pengembangan()
        +pemanggangan()
        +topping()
    }
    ProsesStandar <|.. ProdukRoti
    ProdukRoti <|-- KueKering
    ProdukRoti <|-- RotiManis
    ProdukRoti <|-- Croissant
    KueKering <|-- ButterCookies
    KueKering <|-- Muffin
    Mengembang <|.. RotiManis
    Mengembang <|.. Croissant
    Mengembang <|.. Muffin
    BisaTopping <|.. ButterCookies
    BisaTopping <|.. Muffin
```

### 5.2 Versi PlantUML
```plantuml
@startuml
interface ProsesStandar {
  +baking()
  +packaging()
  +labeling()
}
interface Mengembang {
  +pengembangan()
}
interface BisaTopping {
  +topping()
}
abstract class ProdukRoti {
  -nama
  -kode
  -bahan_baku
  -biaya_produksi
  -harga_jual
  -pcs_per_batch
  +{abstract} pengadonan()
  +{abstract} pemanggangan()
  +baking()
  +packaging()
  +labeling()
  +hitung_bahan()
  +estimasi_profit()
  +tampilkan_info()
}
abstract class KueKering
class RotiManis
class Croissant
class ButterCookies
class Muffin

ProdukRoti ..|> ProsesStandar
KueKering --|> ProdukRoti
RotiManis --|> ProdukRoti
Croissant --|> ProdukRoti
ButterCookies --|> KueKering
Muffin --|> KueKering
RotiManis ..|> Mengembang
Croissant ..|> Mengembang
Muffin ..|> Mengembang
ButterCookies ..|> BisaTopping
Muffin ..|> BisaTopping
@enduml
```

## 6. Analisis Profit

Dengan harga & biaya pada `data_resep.md`, estimasi profit produksi 1 batch tiap produk:

| Produk | Profit/Batch (Rp) | Keterangan |
|---|---:|---|
| Muffin | 42.000 | Margin tertinggi |
| Croissant | 36.000 | Harga jual premium |
| Roti Manis | 25.000 | Produk volume |
| Butter Cookies | 20.000 | Margin per pcs kecil, volume besar |

Seluruh produk menghasilkan profit positif (UNTUNG).

## 7. Pengujian

Program telah diuji melalui:
- **Unit test** (`tests/test_produk.py`) — 5 test, seluruhnya PASS (estimasi profit & pengecekan interface).
- **Uji manual** seluruh menu — screenshot terlampir pada folder `screenshots/`.

## 8. Kesimpulan

Sistem berhasil mengelola data produk, menghitung estimasi profit, dan mensimulasikan proses produksi.
Konsep OOP (abstraksi, inheritance, dan interface) berhasil diterapkan sehingga program mudah
dikembangkan untuk menambah jenis produk baru tanpa mengubah struktur inti.
