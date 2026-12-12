"""Small demo wiring the classes together. Run from this folder:
    python3 demo.py
"""

from alert_listener import EmailAlertListener
from inventory_manager import InventoryManager


if __name__ == "__main__":
    manager = InventoryManager(["WAREHOUSE_EAST", "WAREHOUSE_WEST"])
    manager.set_low_stock_alert("WAREHOUSE_EAST", "PROD_123", 10,
                                EmailAlertListener())

    manager.add_stock("WAREHOUSE_EAST", "PROD_123", 50)
    manager.add_stock("WAREHOUSE_WEST", "PROD_123", 5)

    print("Can fulfill 20:", manager.get_warehouses_with_availability("PROD_123", 20))
    print("Transfer 30 EAST->WEST:", manager.transfer("PROD_123", "WAREHOUSE_EAST", "WAREHOUSE_WEST", 30))
    print("Can fulfill 20:", manager.get_warehouses_with_availability("PROD_123", 20))
    # EAST now has 20; removing 15 crosses the threshold of 10 -> alert fires
    print("Remove 15 from EAST:", manager.remove_stock("WAREHOUSE_EAST", "PROD_123", 15))
    # Removing 100 must fail and change nothing
    print("Remove 100 from EAST:", manager.remove_stock("WAREHOUSE_EAST", "PROD_123", 100))
