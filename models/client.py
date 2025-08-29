from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from db.database import Base

class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String)
    company = Column(String)

    # Relationship: One client can have many projects
    projects = relationship("Project", back_populates="client")

    def __repr__(self):
        return f"<Client(name={self.name}, email={self.email})>"
