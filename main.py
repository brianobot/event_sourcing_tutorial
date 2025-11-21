from event_store import EventStore
from inventory import Inventory



def main() -> None:
    store = EventStore()
    inventory = Inventory(store)
    
    inventory.add_item("sword")
    inventory.add_item("shield")
    inventory.add_item("helmet")
    inventory.add_item("armour")
    inventory.add_item("spear")
    inventory.add_item("bow")
    
    inventory.remove_item("sword")
    
    print(inventory.get_items())
    print(inventory.get_count("banana"))
    

if __name__ == "__main__":
    main()