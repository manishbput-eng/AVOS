from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database.base import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)

    project_name = Column(String)

    client_name = Column(String)

    status = Column(String)

    pm_name = Column(String)
