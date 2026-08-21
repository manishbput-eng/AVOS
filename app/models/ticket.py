from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database.base import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True)

    ticket_no = Column(String)

    site = Column(String)

    engineer = Column(String)

    priority = Column(String)

    status = Column(String)

