from pydantic import BaseModel

class Visit(BaseModel):
    patient_name: str
    date_of_visit: str
    notes: str