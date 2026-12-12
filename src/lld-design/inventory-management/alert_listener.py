"""AlertListener — the low-stock callback contract (Observer pattern).

The Warehouse depends only on this interface, never on concrete
notification code, so email / webhook / logging implementations can be
swapped in without touching warehouse code (Dependency Inversion).
"""

from abc import ABC, abstractmethod


class AlertListener(ABC):
    @abstractmethod
    def on_low_stock(self, warehouse_id: str, product_id: str,
                     current_quantity: int) -> None:
        """Called when stock in a warehouse crosses below a threshold."""
        raise NotImplementedError


class EmailAlertListener(AlertListener):
    """Example implementation from the article."""

    def on_low_stock(self, warehouse_id, product_id, current_quantity):
        print(f"[email] Stock alert: {product_id} is low in "
              f"{warehouse_id} ({current_quantity} left)")
