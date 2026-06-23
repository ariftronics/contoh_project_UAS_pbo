"""Interface Mengembang: untuk produk yang melalui proses pengembangan (proofing).

Hanya diterapkan pada: Roti Manis, Croissant, dan Muffin.
"""
from abc import ABC, abstractmethod


class Mengembang(ABC):
    """Interface untuk produk yang mengalami fase pengembangan."""

    @abstractmethod
    def pengembangan(self):
        """Proses pengembangan/proofing adonan."""
        ...
