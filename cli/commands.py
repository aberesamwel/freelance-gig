from db.database import SessionLocal, engine, Base
from models.client import Client
from models.project import Project
from models.invoice import Invoice

# Create tables
Base.metadata.create_all(engine)

session = SessionLocal()

# ---------------- CLIENT COMMANDS ----------------
def add_client():
    name = input("Enter client name: ")
    email = input("Enter client email: ")
    phone = input("Enter client phone: ")
    company = input("Enter client company: ")

    client = Client(name=name, email=email, phone=phone, company=company)
    session.add(client)
    session.commit()
    print(f"✅ Client {name} added successfully.")

def list_clients():
    clients = session.query(Client).all()
    # Convert ORM objects into a list of dicts
    client_list = [
        {"id": c.id, "name": c.name, "email": c.email, "company": c.company}
        for c in clients
    ]
    print("\n📋 Clients:")
    for cl in client_list:
        print(f"{cl['id']} | {cl['name']} | {cl['email']} | {cl['company']}")

# ---------------- PROJECT COMMANDS ----------------
def add_project():
    client_id = int(input("Enter client ID to assign project: "))
    title = input("Enter project title: ")
    description = input("Enter project description: ")
    status = "Pending"

    project = Project(
        title=title,
        description=description,
        status=status,
        client_id=client_id
    )
    session.add(project)
    session.commit()
    print(f"✅ Project '{title}' added for Client ID {client_id}.")

def list_projects():
    projects = session.query(Project).all()
    # Use tuples for project summary
    project_tuples = [(p.id, p.title, p.status, p.client_id) for p in projects]

    print("\n📋 Projects:")
    for pid, title, status, cid in project_tuples:
        print(f"{pid} | {title} | {status} | ClientID: {cid}")

# ---------------- INVOICE COMMANDS ----------------
def add_invoice():
    project_id = int(input("Enter project ID: "))
    invoice_no = input("Enter invoice number: ")
    amount = float(input("Enter invoice amount: "))
    status = "Unpaid"

    invoice = Invoice(
        invoice_no=invoice_no,
        amount=amount,
        project_id=project_id,
        status=status
    )
    session.add(invoice)
    session.commit()
    print(f"✅ Invoice {invoice_no} created for Project ID {project_id}.")

def list_invoices():
    invoices = session.query(Invoice).all()
    # Mix: store as list of dicts for flexibility
    invoice_list = [
        {
            "id": inv.id,
            "invoice_no": inv.invoice_no,
            "amount": inv.amount,
            "status": inv.status,
            "project_id": inv.project_id,
        }
        for inv in invoices
    ]

    print("\n📋 Invoices:")
    for inv in invoice_list:
        print(
            f"{inv['id']} | {inv['invoice_no']} | ${inv['amount']} | {inv['status']} | ProjectID: {inv['project_id']}"
        )
