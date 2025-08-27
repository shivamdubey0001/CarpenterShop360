# inventory.py
import json
from datetime import datetime

def load_inventory():
    try:
        with open('data.json', 'r') as file:
            data = json.load(file)
            return data.get("inventory", [])
    except FileNotFoundError:
        return []

def save_inventory(inventory):
    try:
        with open('data.json', 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {}

    data["inventory"] = inventory

    with open('data.json', 'w') as file:
        json.dump(data, file, indent=4)

def add_inventory_item():
    inventory = load_inventory()

    item = input("Item Name: ")
    quantity = int(input("Quantity: "))
    unit_cost = float(input("Unit Cost: "))

    # Check if item already exists
    for inv_item in inventory:
        if inv_item["item"].lower() == item.lower():
            inv_item["quantity"] += quantity
            save_inventory(inventory)
            print(f"Updated quantity for '{item}'. New total: {inv_item['quantity']}")
            return

    # If item doesn't exist, add new
    inventory_item = {
        "id": len(inventory) + 1,
        "item": item,
        "quantity": quantity,
        "unit_cost": unit_cost,
        "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    inventory.append(inventory_item)
    save_inventory(inventory)
    print(f"Item '{item}' added to inventory!")

def view_inventory():
    inventory = load_inventory()

    if not inventory:
        print("Inventory is empty.")
        return

    total_value = 0
    for item in inventory:
        item_value = item["quantity"] * item["unit_cost"]
        total_value += item_value
        print(f"ID: {item['id']}")
        print(f"Item: {item['item']}")
        print(f"Quantity: {item['quantity']}")
        print(f"Unit Cost: ₹{item['unit_cost']:.2f}")
        print(f"Total Value: ₹{item_value:.2f}")
        print("-" * 30)

    print(f"Total Inventory Value: ₹{total_value:.2f}")

def update_inventory_item():
    inventory = load_inventory()
    view_inventory()

    if not inventory:
        return

    try:
        item_id = int(input("Enter item ID to update: "))
        for item in inventory:
            if item["id"] == item_id:
                print("Leave field blank to keep current value:")
                item_name = input(f"Item Name ({item['item']}): ") or item["item"]
                quantity = input(f"Quantity ({item['quantity']}): ")
                quantity = int(quantity) if quantity else item["quantity"]
                unit_cost = input(f"Unit Cost ({item['unit_cost']}): ")
                unit_cost = float(unit_cost) if unit_cost else item["unit_cost"]

                item["item"] = item_name
                item["quantity"] = quantity
                item["unit_cost"] = unit_cost
                item["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                save_inventory(inventory)
                print("Inventory item updated successfully!")
                return
        print("Item ID not found.")
    except ValueError:
        print("Please enter valid numbers.")

def delete_inventory_item():
    inventory = load_inventory()
    view_inventory()

    if not inventory:
        return

    try:
        item_id = int(input("Enter item ID to delete: "))
        for i, item in enumerate(inventory):
            if item["id"] == item_id:
                confirm = input(f"Are you sure you want to delete {item['item']}? (y/n): ")
                if confirm.lower() == 'y':
                    del inventory[i]
                    save_inventory(inventory)
                    print("Item deleted successfully!")
                return
        print("Item ID not found.")
    except ValueError:
        print("Please enter a valid ID.")