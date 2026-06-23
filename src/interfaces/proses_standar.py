"""Interface ProsesStandar: standarisasi tindakan baking, packaging, labeling.

Diterapkan oleh SEMUA produk roti.
"""
from abc import ABC, abstractmethod


class ProsesStandar(ABC):
    """Interface untuk proses standar yang wajib dimiliki semua produk."""

    @abstractmethod
    def baking(self):
        """Proses memanggang produk."""
        ...

    @abstractmethod
    def packaging(self):
        """Proses mengemas produk."""
        ...

    @abstractmethod
    def labeling(self):
        """Proses memberi label produk."""
        ...
