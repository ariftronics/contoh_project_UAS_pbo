"""Logika kalkulator estimasi profit."""


def tampilkan_estimasi_profit(produk, jumlah_pcs):
    """Menghitung & menampilkan estimasi profit suatu produk."""
    total_biaya, total_pendapatan, profit = produk.estimasi_profit(jumlah_pcs)
    print(f"\n=== Estimasi Profit: {produk.nama} ({jumlah_pcs} pcs) ===")
    print(f"Total biaya produksi : Rp{total_biaya:,.0f}")
    print(f"Total pendapatan     : Rp{total_pendapatan:,.0f}")
    print(f"Estimasi profit      : Rp{profit:,.0f}")
    if profit > 0:
        print("Status               : UNTUNG")
    elif profit < 0:
        print("Status               : RUGI")
    else:
        print("Status               : IMPAS (Break Even Point)")
    return profit
