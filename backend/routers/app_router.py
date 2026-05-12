"""Application routes: CRUD for job applications."""
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import Application, User
from schemas import ApplicationCreate, ApplicationUpdate, ApplicationOut
from auth import get_current_user

router = APIRouter(prefix="/api/applications", tags=["applications"])


@router.get("", response_model=List[ApplicationOut])
def list_applications(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    apps = (
        db.query(Application)
        .filter(Application.user_id == user.id)
        .order_by(Application.created_at.desc())
        .all()
    )
    return [_serialize(a) for a in apps]


@router.post("", response_model=ApplicationOut, status_code=status.HTTP_201_CREATED)
def create_application(
    data: ApplicationCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    app = Application(user_id=user.id, **data.model_dump())
    db.add(app)
    db.commit()
    db.refresh(app)
    return _serialize(app)


@router.put("/{app_id}", response_model=ApplicationOut)
def update_application(
    app_id: int,
    data: ApplicationUpdate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    app = (
        db.query(Application)
        .filter(Application.id == app_id, Application.user_id == user.id)
        .first()
    )
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(app, key, value)
    db.commit()
    db.refresh(app)
    return _serialize(app)


@router.delete("/{app_id}")
def delete_application(
    app_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    app = (
        db.query(Application)
        .filter(Application.id == app_id, Application.user_id == user.id)
        .first()
    )
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    db.delete(app)
    db.commit()
    return {"success": True}


def _serialize(app: Application) -> dict:
    return {
        "id": app.id,
        "user_id": app.user_id,
        "company": app.company,
        "position": app.position,
        "status": app.status,
        "salary": app.salary or "",
        "notes": app.notes or "",
        "url": app.url or "",
        "created_at": app.created_at.isoformat() if app.created_at else "",
    }
