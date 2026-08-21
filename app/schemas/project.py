from typing import Optional

from pydantic import BaseModel, ConfigDict


class ProjectCreate(BaseModel):
    project_name: str
    client_name: str
    status: Optional[str] = "Active"
    pm_name: Optional[str] = None


class ProjectUpdate(BaseModel):
    project_name: Optional[str] = None
    client_name: Optional[str] = None
    status: Optional[str] = None
    pm_name: Optional[str] = None


class ProjectResponse(BaseModel):
    id: int
    project_name: Optional[str] = None
    client_name: Optional[str] = None
    status: Optional[str] = None
    pm_name: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
