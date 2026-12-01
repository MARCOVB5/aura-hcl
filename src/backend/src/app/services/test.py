from app.errors import Conflict, NotFound
from app.models.patient import Patient
from app.models.pathology import ALLERGY_TYPE_CODE, Pathology
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.dao.vital_signs import VitalSignsDAO
from app.models.vitalSigns import VitalSigns

class TestManagementService:
    def __init__(self, session: Session):
        self.session = session

    def create_vital_sign(self) -> None:
        vs = VitalSigns(1, 10, 1)
        dao = VitalSignsDAO(self.session)
        dao.create(vs)
        self.session.commit()



