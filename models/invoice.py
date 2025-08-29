from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from sqlalchemy.orm import relationship
from db.database import Base

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True)
    invoice_no = Column(String, unique=True, nullable=False)
    amount = Column(Float, nullable=False)
    due_date = Column(Date)
    status = Column(String, default="Unpaid")

    # Foreign Key
    project_id = Column(Integer, ForeignKey("projects.id"))

    # Relationship
    project = relationship("Project", back_populates="invoices")

    def __repr__(self):
        return f"<Invoice(no={self.invoice_no}, status={self.status})>"
