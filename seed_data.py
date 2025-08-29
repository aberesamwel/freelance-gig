from faker import Faker
from db.database import SessionLocal, engine, Base
from models.client import Client
from models.project import Project
from models.invoice import Invoice
import random
from datetime import datetime, timedelta

# Create tables
Base.metadata.create_all(engine)

# Initialize Faker and session
fake = Faker()
session = SessionLocal()

def seed_clients(count=10):
    """Generate fake clients"""
    clients = []
    for _ in range(count):
        client = Client(
            name=fake.name(),
            email=fake.unique.email(),
            phone=fake.phone_number(),
            company=fake.company()
        )
        clients.append(client)
        session.add(client)
    
    session.commit()
    print(f"✅ Added {count} fake clients")
    return clients

def seed_projects(clients, count=20):
    """Generate fake projects for existing clients"""
    projects = []
    statuses = ["Pending", "In Progress", "Completed", "On Hold"]
    
    for _ in range(count):
        client = random.choice(clients)
        start_date = fake.date_between(start_date='-1y', end_date='today')
        due_date = start_date + timedelta(days=random.randint(30, 180))
        
        project = Project(
            title=fake.catch_phrase(),
            description=fake.text(max_nb_chars=200),
            status=random.choice(statuses),
            start_date=start_date,
            due_date=due_date,
            client_id=client.id
        )
        projects.append(project)
        session.add(project)
    
    session.commit()
    print(f"✅ Added {count} fake projects")
    return projects

def seed_invoices(projects, count=15):
    """Generate fake invoices for existing projects"""
    invoice_statuses = ["Paid", "Unpaid", "Overdue"]
    
    for _ in range(count):
        project = random.choice(projects)
        
        invoice = Invoice(
            invoice_no=f"INV-{fake.random_number(digits=6)}",
            amount=round(random.uniform(500, 5000), 2),
            status=random.choice(invoice_statuses),
            project_id=project.id
        )
        session.add(invoice)
    
    session.commit()
    print(f"✅ Added {count} fake invoices")

def main():
    """Main function to seed all data"""
    print("🌱 Starting database seeding...")
    
    # Clear existing data (optional)
    # session.query(Invoice).delete()
    # session.query(Project).delete()
    # session.query(Client).delete()
    # session.commit()
    
    # Seed data
    clients = seed_clients(10)
    projects = seed_projects(clients, 20)
    seed_invoices(projects, 15)
    
    print("🎉 Database seeding completed!")
    session.close()

if __name__ == "__main__":
    main()