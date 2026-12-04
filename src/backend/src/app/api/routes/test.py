from typing import Annotated

from fastapi import APIRouter, Query, status
from fastapi import Depends

from app.deps import TestManagementServiceDep

from sqlalchemy.orm import Session
from app.db import get_db

router = APIRouter(prefix="/api", tags=["tests"])

#DBSession = Annotated[Session, Depends(get_db)]

@router.post("/tests")
def test(service: TestManagementServiceDep):
    service.create_vital_sign()
    return "tested"
