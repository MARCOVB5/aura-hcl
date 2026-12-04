from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.models.capturedVitalSign import CapturedVitalSign 

class CapturedVitalSignDAO:
    """
    Query and persist 'VitalSigns' records, including active-stay resolution

    Mutating methods flush changes to the session without committing so the calling
    service owns the transaction boundary
    """

    def __init__(self, session: Session):
        self.session = session

    def get(self, id: int) -> CapturedVitalSign | None:
        return self.session.get(CapturedVitalSign, id)
    
    def create(self, capturedVitalSign: CapturedVitalSign) -> CapturedVitalSign:
        self.session.add(capturedVitalSign)
        self.session.flush()
        return capturedVitalSign 

    def delete(self, capturedVitalSign: CapturedVitalSign) -> None:
        self.session.delete(capturedVitalSign)
        self.session.flush()

    def list_all(self, encounter_id: int, limit: int = 100) -> list[CapturedVitalSign]:
        cvsl = (select(CapturedVitalSign).where(CapturedVitalSign.encounter_id == encounter_id).order_by(CapturedVitalSign.id).limit(limit))
        return list(self.session.scalars(cvsl))
