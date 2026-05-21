from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from typing import List
from app.core.config import settings
from tavily import TavilyClient
import json

class JobListingSchema(BaseModel):
    job_id: str = Field(description="A unique identifier string for tracking this specific job mapping.")
    job_title: str = Field(description="Title of the job role.")
    company: str = Field(description="Company offering the position.")
    location: str = Field(description="Job location details.")
    salary: str = Field(description="Salary range or 'Not specified'.")
    job_link: str = Field(description="Direct web URL to apply for the position.")
    match_score: int = Field(description="Score from 0 to 100 assessing compatibility with the candidate's profile.")

class JobSearchResults(BaseModel):
    jobs: List[JobListingSchema]

llm = ChatOpenAI(model=settings.MODEL_NAME, temperature=0)

def search_jobs(state: dict) -> dict:
    print("--- [Agent 2] Starting Real-Time Active Job Hunt ---")
    
    parsed_resume = state.get("parsed_resume") or {}
    preferences = state.get("preferences") or {}
    location = preferences.get("location", "Bangalore")
    
    if not parsed_resume:
        print("Error: No resume analysis available from Agent 1.")
        return {"job_listings": []}

    recommended_roles = parsed_resume.get("recommended_roles", [])
    skills = parsed_resume.get("skills", [])

    if not recommended_roles:
        roles_query = '"Data Scientist" OR "Machine Learning Engineer"'
    else:
        # Prioritize data science & AI engineering roles matching your profile
        roles_query = " OR ".join([f'"{role}"' for role in recommended_roles[:3]])
        
    # ----------------------------------------------------------------------
    # STRATEGY 1: Strict Google Dorking parameters to target direct ATS boards
    # We explicitly strip out ads, aggregators, and senior keywords
    # ----------------------------------------------------------------------
    ats_footprints = '("greenhouse.io/jobs" OR "jobs.lever.co")'
    banned_terms = '-site:linkedin.com -site:naukri.com -site:glassdoor.com -site:indeed.com -senior -lead -principal -manager -promoted -sponsored -ad'
    urgency_keywords = '("apply now" OR "hiring now" OR "open vacancy")'
    experience_level = '("fresher" OR "junior" OR "entry level" OR "0-2 years experience")'
    
    search_query = f"({roles_query}) {experience_level} {urgency_keywords} in {location} {ats_footprints} {banned_terms}"
    print(f"Agent 2 Real-Time Query: '{search_query}'")

    try:
        tavily_client = TavilyClient(api_key=settings.TAVILY_API_KEY)
        # Using search_depth="advanced" tells Tavily to execute deeper, high-quality analysis 
        raw_results = tavily_client.search(
            query=search_query, 
            search_depth="advanced", 
            max_results=10
        ) 
    except Exception as e:
        print(f"Tavily API call failed: {e}.")
        raw_results = {"results": []}
    
    # ----------------------------------------------------------------------
    # STRATEGY 2: Strict LLM Bouncer filtering for fresh, unexpired roles
    # ----------------------------------------------------------------------
    prompt_template = PromptTemplate(
        template="""
        Analyze these live web search results for a candidate seeking entry-level Data Science / AI Engineer roles.
        Extract exactly 3 highly relevant, active, and open jobs.
        
        STRICT FILTERING INSTRUCTIONS:
        1. NO EXPIRED/ADVERTISED JOBS: Check the snippets carefully. If a link mentions "Job closed", "No longer accepting applications", "Archive", or looks like an advertisement aggregator, skip it entirely.
        2. NO SENIOR ROLES: If the position requires 3+ years of experience, a PhD, or states 'Senior/Lead', reject it. Focus strictly on Fresher, Intern, or Junior tracks.
        3. DIRECT LINKS ONLY: The 'job_link' must point directly to the greenhouse.io or jobs.lever.co application form where the user can immediately submit their resume. Do not link to homepages or search dashboards.

        Skills: {skills}
        Search Metadata: {search_data}
        """,
        input_variables=["skills", "search_data"]
    )
    
    structured_llm = llm.with_structured_output(JobSearchResults)
    chain = prompt_template | structured_llm
    
    analysis_input = {
        "skills": ", ".join(skills) if skills else "Python, Machine Learning, Data Science",
        "search_data": json.dumps(raw_results)
    }
    
    try:
        structured_output = chain.invoke(analysis_input)
    except Exception as e:
        print(f"LLM validation parsing failed: {e}")
        return {"job_listings": []}
    
    if structured_output is None:
        extracted_jobs = []
    elif isinstance(structured_output, dict):
        extracted_jobs = structured_output.get("jobs", [])
    else:
        extracted_jobs = structured_output.jobs if hasattr(structured_output, 'jobs') else []

    print(f"--- [Agent 2] Extraction Complete: {len(extracted_jobs)} verified ready-to-apply jobs found ---")
    
    jobs_dict_list = []
    for job in extracted_jobs:
        if isinstance(job, dict):
            jobs_dict_list.append(job)
        else:
            jobs_dict_list.append(job.model_dump())
            
    return {"job_listings": jobs_dict_list}