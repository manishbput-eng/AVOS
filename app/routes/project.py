from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.auth.rbac import require_role
from app.database.session import get_db
from app.schemas.project import (
    ProjectCreate,
    ProjectUpdate,
    ProjectResponse,
)
from app.services.project_service import (
    create_project,
    get_projects,
    get_project,
    update_project,
    delete_project,
)

router = APIRouter(
    prefix="/api/projects",
    tags=["Projects"]
)


@router.post(
    "",
    response_model=ProjectResponse,
    status_code=201,
)
def create_project_endpoint(
    project: ProjectCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_role(
            "Super Admin",
            "Admin"
        )
    ),
):
    return create_project(db, project)


@router.get(
    "",
    response_model=list[ProjectResponse],
)
def list_projects(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return get_projects(db)


@router.get(
    "/{project_id}",
    response_model=ProjectResponse,
)
def get_project_endpoint(
    project_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    project = get_project(db, project_id)

    if not project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return project


@router.put(
    "/{project_id}",
    response_model=ProjectResponse,
)
def update_project_endpoint(
    project_id: int,
    project_data: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_role(
            "Super Admin",
            "Admin"
        )
    ),
):
    project = get_project(db, project_id)

    if not project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return update_project(db, project, project_data)


@router.delete(
    "/{project_id}",
)
def delete_project_endpoint(
    project_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_role(
            "Super Admin",
            "Admin"
        )
    ),
):
    project = get_project(db, project_id)

    if not project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    delete_project(db, project)

    return {
        "message": "Project deleted successfully",
        "id": project_id,
    }
