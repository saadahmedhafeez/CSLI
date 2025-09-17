from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.user import UserCreate
from ..crud.user import user_crud
from ..utils.responses import success, created, not_found, error_message

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        db_user = user_crud.create(db=db, obj_in=user)
        return created({"id": db_user.id, "username": db_user.username, "email": db_user.email})
    except Exception as e:
        return error_message(str(e))


@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_crud.get(db=db, id=user_id)
    if not db_user:
        return not_found("User")
    return success({"id": db_user.id, "username": db_user.username, "email": db_user.email})


@router.get("/")
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = user_crud.get_multi(db=db, skip=skip, limit=limit)
    return success([{"id": u.id, "username": u.username, "email": u.email} for u in users])
