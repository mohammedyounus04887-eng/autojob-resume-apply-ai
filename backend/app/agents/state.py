from typing import TypedDict, List, Optional
from app.models.schemas import ResumeAnalysis

# This state object is passed from agent to agent in our graph
class AutoJobState(TypedDict):
    resume_text: str                   # Raw text input from uploaded PDF
    preferences: dict                  # User choices (e.g., location, remote preference)
    parsed_resume: Optional[ResumeAnalysis]  # Agent 1 updates this field
    job_listings: Optional[List[dict]] # Agent 2 will update this field
    approved_jobs: Optional[List[dict]] # Populated after the user hits "Approve"
    application_results: Optional[List[dict]] # Agent 3 & 4 execution details