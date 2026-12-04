from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.models.vitalSigns import VitalSigns

class VitalSignsDAO:
    """
    Query and persist 'VitalSigns' records, including active-stay resolution

    Mutating methods flush changes to the session without committing so the calling
    service owns the transaction boundary
    """

    def __init__(self, session: Session):
        self.session = session

    def get(self, id: int) -> VitalSigns | None:
        return self.session.get(VitalSigns, id)
    
    def create(self, vitalSigns: VitalSigns) -> VitalSigns:
        self.session.add(vitalSigns)
        self.session.flush()
        return vitalSigns

    def delete(self, vitalSigns: VitalSigns) -> None:
        self.session.delete(vitalSigns)
        self.session.flush()
