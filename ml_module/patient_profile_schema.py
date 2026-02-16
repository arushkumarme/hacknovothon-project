from dataclasses import dataclass
from typing import List


@dataclass
class PatientProfile:
    patient_id: str
    age: int
    gender: str
    medical_knowledge_level: str
    anxiety_level: str
    existing_conditions: List[str]
    language_preference: str
    explanation_level: str
