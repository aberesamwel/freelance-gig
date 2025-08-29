# 💼 Freelance Gig Manager

A comprehensive command-line application built with Python and SQLAlchemy for managing freelance projects, clients, and invoices. This tool helps freelancers organize their business operations with an intuitive CLI interface and robust database management.

## 🚀 Features

- **Client Management**: Add, list, and manage client information including contact details and company information
- **Project Tracking**: Create and monitor projects with status tracking (Pending, In Progress, Completed, On Hold)
- **Invoice Generation**: Generate and track invoices linked to specific projects with payment status monitoring
- **Fake Data Generation**: Built-in Faker integration for testing and development with realistic sample data
- **Database Migrations**: Alembic integration for seamless database schema management
- **Relational Data**: Proper foreign key relationships between clients, projects, and invoices

## 🛠️ Tech Stack

- **Python 3.x**: Core programming language
- **SQLAlchemy**: ORM for database operations
- **SQLite**: Lightweight database for data storage
- **Alembic**: Database migration management
- **Faker**: Realistic fake data generation for testing
- **CLI Interface**: Interactive command-line menu system

## 📁 Project Structure

```
freelance_gig_manager/
├── alembic/                 # Database migrations
│   ├── versions/           # Migration files
│   ├── env.py             # Alembic environment configuration
│   └── script.py.mako     # Migration template
├── cli/                    # Command-line interface
│   ├── __init__.py
│   └── commands.py        # Core CRUD operations
├── db/                    # Database configuration
│   ├── __init__.py
│   └── database.py        # SQLAlchemy setup and engine
├── models/                # Database models (ORM)
│   ├── __init__.py
│   ├── client.py         # Client model with relationships
│   ├── project.py        # Project model with foreign keys
│   └── invoice.py        # Invoice model with project links
├── main.py               # Application entry point and menu
├── seed_data.py          # Fake data generation script
├── alembic.ini           # Alembic configuration file
├── freelance_manager.db  # SQLite database file
└── README.md            # Project documentation
```

## 🔧 Installation & Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd freelance_gig_manager
```

2. **Install dependencies**
```bash
pip install sqlalchemy alembic faker
```

3. **Initialize database**
```bash
python main.py
```

## 🎮 Usage

### Running the Application
```bash
python main.py
```

### Menu Options
```
📌 Freelance Gig Manager
1. Add Client
2. List Clients
3. Add Project
4. List Projects
5. Add Invoice
6. List Invoices
7. Add Fake Client
8. Generate Fake Data (5 clients + 8 projects)
9. Exit
```

### Database Operations

**Add a Client:**
- Enter client name, email, phone, and company
- Automatically generates unique ID

**Create Projects:**
- Link projects to existing clients
- Track project status and descriptions
- Set start and due dates

**Generate Invoices:**
- Create invoices for specific projects
- Track payment status (Paid/Unpaid/Overdue)
- Automatic invoice numbering

## 📊 Database Schema

### Client Table
```sql
CREATE TABLE clients (
    id INTEGER PRIMARY KEY,
    name VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    phone VARCHAR,
    company VARCHAR
);
```

### Project Table
```sql
CREATE TABLE projects (
    id INTEGER PRIMARY KEY,
    title VARCHAR NOT NULL,
    description VARCHAR,
    status VARCHAR DEFAULT 'Pending',
    start_date DATE,
    due_date DATE,
    client_id INTEGER REFERENCES clients(id)
);
```

### Invoice Table
```sql
CREATE TABLE invoices (
    id INTEGER PRIMARY KEY,
    invoice_no VARCHAR NOT NULL,
    amount DECIMAL,
    status VARCHAR DEFAULT 'Unpaid',
    project_id INTEGER REFERENCES projects(id)
);
```

## 🔗 Relationships

- **Client → Projects**: One-to-Many (One client can have multiple projects)
- **Project → Invoices**: One-to-Many (One project can have multiple invoices)
- **Client → Invoices**: Indirect relationship through projects

## 🧪 Testing with Fake Data

The application includes Faker integration for generating realistic test data:

```python
# Generate single fake client
python main.py  # Choose option 7

# Generate bulk fake data
python main.py  # Choose option 8
```

## 🗄️ Database Migrations

Using Alembic for database version control:

```bash
# Create new migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Check migration status
alembic current
```

## 🎯 Use Cases

- **Freelancers**: Track multiple clients and their projects
- **Small Agencies**: Manage client relationships and project deliverables
- **Consultants**: Monitor project progress and invoice generation
- **Students**: Learn database relationships and CLI development

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🔮 Future Enhancements

- [ ] Web interface using Flask/FastAPI
- [ ] Export invoices to PDF
- [ ] Email notifications for overdue invoices
- [ ] Project time tracking
- [ ] Revenue analytics and reporting
- [ ] Multi-currency support
- [ ] Client portal access

---

**Built with ❤️ for the freelance community**