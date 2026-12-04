"""Define patient creation, full-replacement update, and output schemas.

`PatientCreate` and `PatientOut` flatten the phone number (`contact`) and
allergy list (`allergies`) onto the top-level patient payload while mapping
to `Person.telecom` and `Pathology` in the ORM layer.
"""
from pydantic import BaseModel, ConfigDict, Field

from app.models.capturedVitalSign import CapturedVitalSign 

class CapturedVitalSignOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vital_name: str
    is_unique: bool
    list_values: list[tuple[datetime.datetime, float]]
    freq: float
    encounter_id: int
