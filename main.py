# main.py
import json
import os
from datetime import datetime

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def load_data():
    try:
        with open('data.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {"clients": [], "inventory": [], "finance": []}

def save_data(data):
    with open('data.json', 'w') as file:
        json.dump(data, file, indent=4)

def add_client(data):
    clear_screen()
    print("=== Add New Client ===\n")
    name = input("Client Name: ")
    project_type = input("Project Type: ")
    delivery_date = input("Delivery Date (YYYY-MM-DD): ")
    material_needed = input("Materials Needed (comma separated): ")

    client = {
        "id": len(data["clients"]) + 1,
        "name": name,
        "project_type": project_type,
        "delivery_date": delivery_date,
        "material_needed": [m.strip() for m in material_needed.split(",")],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    data["clients"].append(client)
    save_data(data)
    print(f"\nClient '{name}' added successfully!")
    input("\nPress Enter to continue...")

def view_clients(data):
    clear_screen()
    print("=== Client List ===\n")

    if not data["clients"]:
        print("No clients found.")
        input("\nPress Enter to continue...")
        return

    for client in data["clients"]:
        print(f"ID: {client['id']}")
        print(f"Name: {client['name']}")
        print(f"Project: {client['project_type']}")
        print(f"Delivery: {client['delivery_date']}")
        print(f"Materials: {', '.join(client['material_needed'])}")
        print("-" * 30)

    input("\nPress Enter to continue...")

def add_inventory(data):
    clear_screen()
    print("=== Add Inventory Item ===\n")
    item = input("Item Name: ")
    quantity = int(input("Quantity: "))
    unit_cost = float(input("Unit Cost: "))

    # Check if item already exists
    for inv_item in data["inventory"]:
        if inv_item["item"].lower() == item.lower():
            inv_item["quantity"] += quantity
            save_data(data)
            print(f"\nUpdated quantity for '{item}'. New total: {inv_item['quantity']}")
            input("\nPress Enter to continue...")
            return

    # If item doesn't exist, add new
    inventory_item = {
        "id": len(data["inventory"]) + 1,
        "item": item,
        "quantity": quantity,
        "unit_cost": unit_cost,
        "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    data["inventory"].append(inventory_item)
    save_data(data)
    print(f"\nItem '{item}' added to inventory!")
    input("\nPress Enter to continue...")

def view_inventory(data):
    clear_screen()
    print("=== Inventory ===\n")

    if not data["inventory"]:
        print("Inventory is empty.")
        input("\nPress Enter to continue...")
        return

    total_value = 0
    for item in data["inventory"]:
        item_value = item["quantity"] * item["unit_cost"]
        total_value += item_value
        print(f"ID: {item['id']}")
        print(f"Item: {item['item']}")
        print(f"Quantity: {item['quantity']}")
        print(f"Unit Cost: ₹{item['unit_cost']:.2f}")
        print(f"Total Value: ₹{item_value:.2f}")
        print("-" * 30)

    print(f"Total Inventory Value: ₹{total_value:.2f}")
    input("\nPress Enter to continue...")

def estimate_job_cost(data):
    clear_screen()
    print("=== Job Cost Estimation ===\n")

    if not data["clients"]:
        print("No clients available. Please add a client first.")
        input("\nPress Enter to continue...")
        return

    print("Select a client:")
    for i, client in enumerate(data["clients"], 1):
        print(f"{i}. {client['name']} - {client['project_type']}")

    try:
        choice = int(input("\nEnter client number: ")) - 1
        if choice < 0 or choice >= len(data["clients"]):
            print("Invalid selection.")
            input("\nPress Enter to continue...")
            return

        client = data["clients"][choice]
        print(f"\nEstimating cost for {client['name']}'s {client['project_type']}")

        # Calculate material costs
        material_cost = 0
        print("\nMaterial Requirements:")
        for material in client["material_needed"]:
            quantity = float(input(f"Quantity needed for {material}: "))

            # Find material in inventory
            found = False
            for inv_item in data["inventory"]:
                if inv_item["item"].lower() == material.lower():
                    material_cost += quantity * inv_item["unit_cost"]
                    print(f"  - {material}: {quantity} units × ₹{inv_item['unit_cost']} = ₹{quantity * inv_item['unit_cost']:.2f}")
                    found = True
                    break

            if not found:
                unit_cost = float(input(f"Unit cost for {material} (not in inventory): ₹"))
                material_cost += quantity * unit_cost
                print(f"  - {material}: {quantity} units × ₹{unit_cost} = ₹{quantity * unit_cost:.2f}")

        # Labor cost
        labor_hours = float(input("\nEstimated labor hours: "))
        labor_rate = float(input("Hourly labor rate: ₹"))
        labor_cost = labor_hours * labor_rate

        # Additional costs
        additional_costs = float(input("Additional costs (transport, etc.): ₹"))

        # Total cost
        total_cost = material_cost + labor_cost + additional_costs
        profit_margin = float(input("Profit margin percentage: "))
        final_price = total_cost * (1 + profit_margin/100)

        # Display estimate
        print("\n=== Cost Estimate ===")
        print(f"Material cost: ₹{material_cost:.2f}")
        print(f"Labor cost: ₹{labor_cost:.2f}")
        print(f"Additional costs: ₹{additional_costs:.2f}")
        print(f"Total cost: ₹{total_cost:.2f}")
        print(f"Price with {profit_margin}% profit: ₹{final_price:.2f}")

        # Save to finance records
        finance_record = {
            "client_id": client["id"],
            "client_name": client["name"],
            "project_type": client["project_type"],
            "estimate_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "material_cost": material_cost,
            "labor_cost": labor_cost,
            "additional_costs": additional_costs,
            "total_cost": total_cost,
            "final_price": final_price,
            "profit_margin": profit_margin,
            "payment_status": "Pending"
        }

        data["finance"].append(finance_record)
        save_data(data)

        print(f"\nEstimate saved for {client['name']}!")

    except ValueError:
        print("Please enter valid numbers.")

    input("\nPress Enter to continue...")

def view_payment_status(data):
    clear_screen()
    print("=== Payment Status ===\n")

    if not data["finance"]:
        print("No financial records found.")
        input("\nPress Enter to continue...")
        return

    for record in data["finance"]:
        print(f"Client: {record['client_name']}")
        print(f"Project: {record['project_type']}")
        print(f"Estimate Date: {record['estimate_date']}")
        print(f"Total Price: ₹{record['final_price']:.2f}")
        print(f"Payment Status: {record['payment_status']}")
        print("-" * 30)

    # Option to update payment status
    try:
        client_id = int(input("\nEnter Client ID to update payment status (0 to skip): "))
        if client_id > 0:
            for record in data["finance"]:
                if record["client_id"] == client_id:
                    new_status = input("Enter new status (Paid/Pending): ").capitalize()
                    if new_status in ["Paid", "Pending"]:
                        record["payment_status"] = new_status
                        save_data(data)
                        print(f"Payment status updated to {new_status}!")
                    else:
                        print("Invalid status. Use 'Paid' or 'Pending'.")
                    break
            else:
                print("Client ID not found.")
    except ValueError:
        print("Invalid input.")

    input("\nPress Enter to continue...")

def generate_report(data):
    clear_screen()
    print("=== Reports ===\n")

    if not data["finance"]:
        print("No financial records available for reporting.")
        input("\nPress Enter to continue...")
        return

    # Calculate totals
    total_estimated = sum(record["final_price"] for record in data["finance"])
    total_paid = sum(record["final_price"] for record in data["finance"] if record["payment_status"] == "Paid")
    total_pending = total_estimated - total_paid

    print(f"Total Estimated Value: ₹{total_estimated:.2f}")
    print(f"Total Received: ₹{total_paid:.2f}")
    print(f"Total Pending: ₹{total_pending:.2f}")

    # Client-wise breakdown
    print("\n=== Client-wise Breakdown ===")
    for record in data["finance"]:
        status_icon = "✓" if record["payment_status"] == "Paid" else "⏳"
        print(f"{status_icon} {record['client_name']}: ₹{record['final_price']:.2f} ({record['payment_status']})")

    input("\nPress Enter to continue...")

def main():
    data = load_data()

    while True:
        clear_screen()
        print("=" * 40)
        print("   CarpenterShop360 - Main Menu")
        print("=" * 40)
        print("1. Add New Client")
        print("2. View Clients")
        print("3. Add Inventory Item")
        print("4. View Inventory")
        print("5. Estimate Job Cost")
        print("6. Payment Status")
        print("7. Generate Report")
        print("8. Exit")
        print("=" * 40)

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_client(data)
        elif choice == "2":
            view_clients(data)
        elif choice == "3":
            add_inventory(data)
        elif choice == "4":
            view_inventory(data)
        elif choice == "5":
            estimate_job_cost(data)
        elif choice == "6":
            view_payment_status(data)
        elif choice == "7":
            generate_report(data)
        elif choice == "8":
            print("Thank you for using CarpenterShop360!")
            break
        else:
            print("Invalid choice. Please try again.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()