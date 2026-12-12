"""Warehouse — inventory for one physical location.

Holds productId -> quantity, enforces the "no negative stock" invariant,
and owns its low-stock alert configurations.

Concurrency: one lock per warehouse guarding the whole inventory map
(coarse-grained — inventory ops are fast in-memory map updates).
The lock is an RLock (reentrant) because InventoryManager.transfer holds
a warehouse's lock while calling add_stock / remove_stock, which
acquire it again — the same assumption Java's synchronized gives the
article's design.
"""

import threading

from alert_config import AlertConfig
from alert_listener import AlertListener


class Warehouse:
    def __init__(self, warehouse_id: str):
        self.id = warehouse_id
        self._inventory: dict[str, int] = {}                    # productId -> qty
        self._alert_configs: dict[str, list[AlertConfig]] = {}  # productId -> configs
        self.lock = threading.RLock()

    # -- stock operations --------------------------------------------------
    def add_stock(self, product_id: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        with self.lock:
            self._inventory[product_id] = \
                self._inventory.get(product_id, 0) + quantity

    def remove_stock(self, product_id: str, quantity: int) -> bool:
        """Returns False (changing nothing) if it would take stock negative."""
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        with self.lock:
            current = self._inventory.get(product_id, 0)
            if current < quantity:
                return False
            new_qty = current - quantity
            self._inventory[product_id] = new_qty
            listeners = self._get_alerts_to_fire(product_id, current, new_qty)
        # Fire callbacks AFTER releasing the lock — never run listener
        # code while holding it.
        for listener in listeners:
            listener.on_low_stock(self.id, product_id, new_qty)
        return True

    def get_stock(self, product_id: str) -> int:
        with self.lock:
            return self._inventory.get(product_id, 0)

    def check_availability(self, product_id: str, quantity: int) -> bool:
        return self.get_stock(product_id) >= quantity

    # -- alerts ------------------------------------------------------------
    def set_low_stock_alert(self, product_id: str, threshold: int,
                            listener: AlertListener) -> None:
        """A product can have several configs (e.g. warn at 20, urgent
        at 10, different listeners for each)."""
        with self.lock:
            self._alert_configs.setdefault(product_id, []).append(
                AlertConfig(threshold, listener))

    def _get_alerts_to_fire(self, product_id: str, previous_qty: int,
                            new_qty: int) -> list[AlertListener]:
        """Crossing check, called with the lock held: fire only when stock
        moves from at-or-above the threshold to below it. This prevents
        duplicate alerts while stock stays low and re-arms automatically
        once stock recovers — no state flags needed."""
        return [config.listener
                for config in self._alert_configs.get(product_id, [])
                if previous_qty >= config.threshold
                and new_qty < config.threshold]
