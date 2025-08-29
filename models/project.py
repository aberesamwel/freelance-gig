from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from db.database import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String)
    status = Column(String, default="Pending")
    start_date = Column(Date)
    due_date = Column(Date)

    # Foreign Key
    client_id = Column(Integer, ForeignKey("clients.id"))

    # Relationships
    client = relationship("Client", back_populates="projects")
    invoices = relationship("Invoice", back_populates="project")

    def __repr__(self):
        return f"<Project(title={self.title}, status={self.status})>"
