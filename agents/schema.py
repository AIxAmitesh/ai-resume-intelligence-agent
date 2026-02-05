from pydantic import BaseModel
from typing import List, Optional

class ResumeSchema(BaseModel):
    name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    skills: Optional[List[str]]
    experience_summary: Optional[str]
    location: Optional[str]
