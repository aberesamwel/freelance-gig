from faker import Faker
from cli.commands import (
    add_client, list_clients, add_project, list_projects, 
    add_invoice, list_invoices
)
from db.database import SessionLocal
from models.client import Client
from models.project import Project
from models.invoice import Invoice
import random

# Initialize Faker
fake = Faker()
session = SessionLocal()

def add_fake_client():
    """Add fake client using Faker"""
    name = fake.name()
    email = fake.unique.email()
    phone = fake.phone_number()
    company = fake.company()
    
    client = Client(name=name, email=email, phone=phone, company=company)
    session.add(client)
    session.commit()
    print(f"🤖 Fake client '{name}' from {company} added!")

def generate_fake_data():
    """Generate multiple fake clients, projects, and invoices"""
    print("🌱 Generating fake data...")
    
    # Add 5 fake clients
    clients = []
    for _ in range(5):
        client = Client(
            name=fake.name(),
            email=fake.unique.email(),
            phone=fake.phone_number(),
            company=fake.company()
        )
        clients.append(client) 
        session.add(client)
    
    session.commit()
    
    # Add 8 fake projects
    statuses = ["Pending", "In Progress", "Completed"]
    for _ in range(8):
        client = random.choice(clients)
        project = Project(
            title=fake.catch_phrase(),
            description=fake.text(max_nb_chars=100),
            status=random.choice(statuses),
            client_id=client.id
        )
        session.add(project)
    
    session.commit()
    print("✅ Generated 5 fake clients and 8 fake projects!")

# ---------------- MAIN MENU ----------------
def menu():
    while True:
        print("\n📌 Freelance Gig Manager")
        print("1. Add Client")
        print("2. List Clients")
        print("3. Add Project")
        print("4. List Projects")
        print("5. Add Invoice")
        print("6. List Invoices")
        print("7. Add Fake Client")
        print("8. Generate Fake Data (5 clients + 8 projects)")
        print("9. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_client()
        elif choice == "2":
            list_clients()
        elif choice == "3":
            add_project()
        elif choice == "4":
            list_projects()
        elif choice == "5":
            add_invoice()
        elif choice == "6":
            list_invoices()
        elif choice == "7":
            add_fake_client()
        elif choice == "8":
            generate_fake_data()
        elif choice == "9":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()
