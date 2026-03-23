from pydantic import BaseModel
from typing import List


class CBTModule(BaseModel):
    technique_name: str
    category: str
    therapeutic_goal: str
    emotion_targets: List[str]
    use_case_patterns: List[str]
    steps: List[str]
    contraindications: List[str]
    risk_level: str
    escalate_if: List[str]
    source_reference: str
