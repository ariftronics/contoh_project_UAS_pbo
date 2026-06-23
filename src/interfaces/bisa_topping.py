"""Interface BisaTopping: untuk produk yang melalui proses topping.

Hanya diterapkan pada produk kue kering: Butter Cookies dan Muffin.
"""
from abc import ABC, abstractmethod


class BisaTopping(ABC):
    """Interface untuk produk yang memiliki proses topping."""

    @abstractmethod
    def topping(self):
        """Proses pemberian topping."""
        ...
