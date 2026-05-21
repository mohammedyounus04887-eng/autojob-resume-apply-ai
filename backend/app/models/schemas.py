from pydantic import BaseModel, Field
from typing import List

class ResumeAnalysis(BaseModel):
    candidate_name: str = Field(description="The full name of the candidate found on the resume.")
    skills: List[str] = Field(description="Core technical and soft skills extracted from the resume.")
    experience: str = Field(description="A brief summary of work history or training highlights.")
    ats_score: int = Field(description="Objective ATS score from 0 to 100 based on formatting and keyword density.")
    recommended_roles: List[str] = Field(description="Target job profiles matching this resume.")
    missing_skills: List[str] = Field(description="Crucial missing skills for target industry roles.")
    resume_summary: str = Field(description="A concise professional summary of the candidate's background.")

class JobListing(BaseModel):
    job_id: str = Field(description="A unique identifier string for tracking this specific job mapping.")
    job_title: str = Field(description="Title of the job opening.")
    company: str = Field(description="Company offering the position.")
    location: str = Field(description="Job location details.")
    salary: str = Field(description="Salary range or 'Not specified'.")
    job_link: str = Field(description="Direct web URL to apply for the position.")
    match_score: int = Field(description="Score from 0 to 100 assessing compatibility with the candidate's profile.")

class JobSearchResults(BaseModel):
    jobs: List[JobListing]

# --- THE MISSING SCHEMA FIX ---
class ApplicationResult(BaseModel):
    job_id: str = Field(description="The unique identifier tracking back to the job model configuration.")
    job_title: str = Field(description="Title of the applied job vacancy.")
    company: str = Field(description="Company applied to.")
    application_status: str = Field(description="Current automation step state, typically 'Applied' or 'Skipped'.")
    applied_at: str = Field(description="ISO timestamp marking execution closure.")
    cover_letter: str = Field(description="The tailored cover letter drafted by the AI.")