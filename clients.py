# clients.py
import json
from datetime import datetime

def load_clients():
    try:
        with open('data.json', 'r') as file:
            data = json.load(file)
            return data.get("clients", [])
    except FileNotFoundError:
        return []

def save_clients(clients):
    try:
        with open('data.json', 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {}

    data["clients"] = clients

    with open('data.json', 'w') as file:
        json.dump(data, file, indent=4)

def add_client():
    clients = load_clients()

    name = input("Client Name: ")
    project_type = input("Project Type: ")
    delivery_date = input("Delivery Date (YYYY-MM-DD): ")
    material_needed = input("Materials Needed (comma separated): ")

    client = {
        "id": len(clients) + 1,
        "name": name,
        "project_type": project_type,
        "delivery_date": delivery_date,
        "material_needed": [m.strip() for m in material_needed.split(",")],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    clients.append(client)
    save_clients(clients)
    print(f"Client '{name}' added successfully!")

def view_clients():
    clients = load_clients()

    if not clients:
        print("No clients found.")
        return

    for client in clients:
        print(f"ID: {client['id']}")
        print(f"Name: {client['name']}")
        print(f"Project: {client['project_type']}")
        print(f"Delivery: {client['delivery_date']}")
        print(f"Materials: {', '.join(client['material_needed'])}")
        print("-" * 30)

def edit_client():
    clients = load_clients()
    view_clients()

    if not clients:
        return

    try:
        client_id = int(input("Enter client ID to edit: "))
        for client in clients:
            if client["id"] == client_id:
                print("Leave field blank to keep current value:")
                name = input(f"Name ({client['name']}): ") or client["name"]
                project_type = input(f"Project Type ({client['project_type']}): ") or client["project_type"]
                delivery_date = input(f"Delivery Date ({client['delivery_date']}): ") or client["delivery_date"]
                materials = input(f"Materials ({', '.join(client['material_needed'])}): ") or ",".join(client["material_needed"])

                client["name"] = name
                client["project_type"] = project_type
                client["delivery_date"] = delivery_date
                client["material_needed"] = [m.strip() for m in materials.split(",")]

                save_clients(clients)
                print("Client updated successfully!")
                return
        print("Client ID not found.")
    except ValueError:
        print("Please enter a valid ID.")

def delete_client():
    clients = load_clients()
    view_clients()

    if not clients:
        return

    try:
        client_id = int(input("Enter client ID to delete: "))
        for i, client in enumerate(clients):
            if client["id"] == client_id:
                confirm = input(f"Are you sure you want to delete {client['name']}? (y/n): ")
                if confirm.lower() == 'y':
                    del clients[i]
                    save_clients(clients)
                    print("Client deleted successfully!")
                return
        print("Client ID not found.")
    except ValueError:
        print("Please enter a valid ID.")