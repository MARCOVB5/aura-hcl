from typing import Annotated

from fastapi import APIRouter, Query, status
from fastapi import Depends

from app.deps import TestManagementServiceDep
from app.deps import VitalSignsManagementServiceDep

from sqlalchemy.orm import Session
from app.db import get_db

router = APIRouter(prefix="/api", tags=["vital signs"])

#DBSession = Annotated[Session, Depends(get_db)]

@router.post("/create_vital_sign")
def create_vital_signs(service: TestManagementServiceDep):
    #service.create_vital_sign()
    return "tested"

@router.post("/create_captured_vital_sign")
def create_captured_vital_sign(service: VitalSignsManagementServiceDep):
    service.create_captured_vital_sign()
    return "created"
