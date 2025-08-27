# finance.py
import json
from datetime import datetime

def load_finance():
    try:
        with open('data.json', 'r') as file:
            data = json.load(file)
            return data.get("finance", [])
    except FileNotFoundError:
        return []

def save_finance(finance):
    try:
        with open('data.json', 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {}

    data["finance"] = finance

    with open('data.json', 'w') as file:
        json.dump(data, file, indent=4)

def estimate_job_cost(clients):
    if not clients:
        print("No clients available. Please add a client first.")
        return None

    print("Select a client:")
    for i, client in enumerate(clients, 1):
        print(f"{i}. {client['name']} - {client['project_type']}")

    try:
        choice = int(input("\nEnter client number: ")) - 1
        if choice < 0 or choice >= len(clients):
            print("Invalid selection.")
            return None

        client = clients[choice]
        print(f"\nEstimating cost for {client['name']}'s {client['project_type']}")

        # Calculate material costs
        material_cost = 0
        print("\nMaterial Requirements:")
        for material in client["material_needed"]:
            quantity = float(input(f"Quantity needed for {material}: "))
            unit_cost = float(input(f"Unit cost for {material}: ₹"))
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

        # Create finance record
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

        return finance_record

    except ValueError:
        print("Please enter valid numbers.")
        return None

def view_payment_status():
    finance = load_finance()

    if not finance:
        print("No financial records found.")
        return

    for record in finance:
        print(f"Client: {record['client_name']}")
        print(f"Project: {record['project_type']}")
        print(f"Estimate Date: {record['estimate_date']}")
        print(f"Total Price: ₹{record['final_price']:.2f}")
        print(f"Payment Status: {record['payment_status']}")
        print("-" * 30)

def update_payment_status():
    finance = load_finance()
    view_payment_status()

    if not finance:
        return

    try:
        client_id = int(input("\nEnter Client ID to update payment status: "))
        for record in finance:
            if record["client_id"] == client_id:
                new_status = input("Enter new status (Paid/Pending): ").capitalize()
                if new_status in ["Paid", "Pending"]:
                    record["payment_status"] = new_status
                    save_finance(finance)
                    print(f"Payment status updated to {new_status}!")
                else:
                    print("Invalid status. Use 'Paid' or 'Pending'.")
                return
        print("Client ID not found.")
    except ValueError:
        print("Invalid input.")

def generate_report():
    finance = load_finance()

    if not finance:
        print("No financial records available for reporting.")
        return

    # Calculate totals
    total_estimated = sum(record["final_price"] for record in finance)
    total_paid = sum(record["final_price"] for record in finance if record["payment_status"] == "Paid")
    total_pending = total_estimated - total_paid

    print(f"Total Estimated Value: ₹{total_estimated:.2f}")
    print(f"Total Received: ₹{total_paid:.2f}")
    print(f"Total Pending: ₹{total_pending:.2f}")

    # Client-wise breakdown
    print("\n=== Client-wise Breakdown ===")
    for record in finance:
        status_icon = "✓" if record["payment_status"] == "Paid" else "⏳"
        print(f"{status_icon} {record['client_name']}: ₹{record['final_price']:.2f} ({record['payment_status']})")