from pydantic import BaseModel, Field
from typing import List, Optional


class ResumeSchema(BaseModel):
    name: Optional[str] = Field(
        None, description="Candidate full name"
    )
    email: Optional[str] = Field(
        None, description="Valid email address"
    )
    phone: Optional[str] = Field(
        None, description="10-digit phone number"
    )
    skills: List[str] = Field(
        default_factory=list, description="List of technical skills"
    )
    experience_summary: Optional[str] = Field(
        None, description="Short professional summary"
    )
    location: Optional[str] = Field(
        None, description="City or region"
    )
