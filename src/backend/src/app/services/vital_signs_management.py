from datetime import datetime

from app.errors import Conflict, NotFound
from app.models.patient import Patient
from app.models.pathology import ALLERGY_TYPE_CODE, Pathology
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.dao.vital_signs import VitalSignsDAO
from app.models.vitalSigns import VitalSigns

from app.dao.captured_vital_sign import CapturedVitalSignDAO
from app.models.capturedVitalSign import CapturedVitalSign

class VitalSignsManagementService:
    def __init__(self, session: Session):
        self.session = session
        self.vital_signs = VitalSignsDAO(self.session)
        self.captured_vital_sign = CapturedVitalSignDAO(self.session)

    def create_vital_signs(self, weightKg: int, heightCm: int, encounterId) -> None:
        vs = VitalSigns(weightKg, heightCm, encounterId)
        self.vital_signs.create(vs)
        self.session.commit()
    
    def create_captured_vital_sign(self) -> None:
        cvs = CapturedVitalSign(1, "vital test", 500, [(datetime.now(), 1), (datetime.now(), 2)], False)
        self.captured_vital_sign.create(cvs)
        self.session.commit()
   
    def get_captured_vital_sign(self, id) -> CapturedVitalSign:
        return self.captured_vital_sign.get(id)

    def list_captured_vital_sign(self, encounter_id: int) -> list[CapturedVitalSign]:
        return self.captured_vital_sign.list_all(encounter_id, limit)
