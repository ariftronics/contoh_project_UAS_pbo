"""Kelas perantara (intermediate) untuk produk kue kering."""
from models.produk_roti import ProdukRoti


class KueKering(ProdukRoti):
    """Subclass perantara untuk produk kering (Butter Cookies, Muffin).

    Tetap abstrak karena pengadonan() & pemanggangan() belum diimplementasi.
    """
    pass
