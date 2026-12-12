"""InventoryManager — facade / orchestrator over a fixed set of warehouses.

Warehouses are configured once at startup (per the requirements); the
manager routes operations to the right warehouse and handles the one
cross-warehouse operation, transfer.
"""

from alert_listener import AlertListener
from warehouse import Warehouse


class InventoryManager:
    def __init__(self, warehouse_ids: list[str]):
        self._warehouses: dict[str, Warehouse] = {
            wid: Warehouse(wid) for wid in warehouse_ids
        }

    def add_stock(self, warehouse_id: str, product_id: str,
                  quantity: int) -> None:
        warehouse = self._warehouses.get(warehouse_id)
        if warehouse is None:
            raise ValueError(f"Unknown warehouse: {warehouse_id}")
        warehouse.add_stock(product_id, quantity)

    def remove_stock(self, warehouse_id: str, product_id: str,
                     quantity: int) -> bool:
        warehouse = self._warehouses.get(warehouse_id)
        if warehouse is None:
            return False
        return warehouse.remove_stock(product_id, quantity)

    def transfer(self, product_id: str, from_warehouse_id: str,
                 to_warehouse_id: str, quantity: int) -> bool:
        """Atomic transfer: validate, lock BOTH warehouses in sorted ID
        order, then remove + add while holding both locks. Consistent
        lock ordering is what prevents deadlock between two transfers
        going in opposite directions."""
        if quantity <= 0:
            return False
        from_warehouse = self._warehouses.get(from_warehouse_id)
        to_warehouse = self._warehouses.get(to_warehouse_id)
        if from_warehouse is None or to_warehouse is None:
            return False

        first_id = min(from_warehouse_id, to_warehouse_id)
        second_id = max(from_warehouse_id, to_warehouse_id)
        with self._warehouses[first_id].lock, \
                self._warehouses[second_id].lock:
            if not from_warehouse.remove_stock(product_id, quantity):
                return False  # insufficient stock — nothing was moved
            to_warehouse.add_stock(product_id, quantity)
            return True

    def get_warehouses_with_availability(self, product_id: str,
                                         quantity: int) -> list[str]:
        return [wid for wid, warehouse in self._warehouses.items()
                if warehouse.check_availability(product_id, quantity)]

    def set_low_stock_alert(self, warehouse_id: str, product_id: str,
                            threshold: int, listener: AlertListener) -> None:
        warehouse = self._warehouses.get(warehouse_id)
        if warehouse is None:
            raise ValueError(f"Unknown warehouse: {warehouse_id}")
        warehouse.set_low_stock_alert(product_id, threshold, listener)
