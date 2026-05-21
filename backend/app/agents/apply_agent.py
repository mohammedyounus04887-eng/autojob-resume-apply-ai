from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from app.core.config import settings
from app.agents.browser_agent import run_browser_apply # <--- Imports your Playwright script
import datetime

llm = ChatOpenAI(model=settings.MODEL_NAME, temperature=0.7)

def auto_apply(state: dict) -> dict:
    print("--- [Agent 3] Tailoring Applications & Generating Cover Letters ---")
    
    # 1. Grab data from the LangGraph memory state
    job_listings = state.get("job_listings") or []
    approved_job_ids = state.get("approved_job_ids") or []
    parsed_resume = state.get("parsed_resume") or {}
    
    if not approved_job_ids:
        print("No jobs approved. Skipping application phase.")
        return {"application_results": []}
        
    # 2. THIS FIXES THE ERROR: Find the exact jobs that match your approved IDs
    matching_jobs = [job for job in job_listings if job.get("job_id") in approved_job_ids]
    
    results = []
    
    # 3. Setup the AI Cover Letter Prompt
    prompt = PromptTemplate(
        template="""
        Write a professional cover letter for a candidate applying for the {job_title} position at {company}.
        Candidate Skills: {skills}
        Keep it concise, impactful, and under 300 words. Format it with basic line breaks.
        """,
        input_variables=["job_title", "company", "skills"]
    )
    
    # 4. Loop through every approved job
    for job in matching_jobs:
        print(f"Drafting Application Package for {job.get('company')}...")
        
        skills_str = ", ".join(parsed_resume.get("skills", ["Data Science", "Python"]))
        
        # Ask the LLM to write the letter
        chain = prompt | llm
        try:
            cover_letter_res = chain.invoke({
                "job_title": job.get("job_title"),
                "company": job.get("company"),
                "skills": skills_str
            })
            cover_letter_text = cover_letter_res.content
        except Exception as e:
            print(f"Failed to generate cover letter: {e}")
            cover_letter_text = "Please find my resume attached."
            
        # 5. PHYSICAL AUTOMATION: Call Playwright to open the browser!
        success = run_browser_apply(
            job_url=job.get("job_link"),
            resume_path="./vinayak_bhushetti_resume.pdf",
            cover_letter=cover_letter_text
        )
        
        # 6. Save the results for the database
        results.append({
            "job_id": job.get("job_id"),
            "job_title": job.get("job_title"),
            "company": job.get("company"),
            "application_status": "Applied" if success else "Failed (Check Browser Logs)",
            "applied_at": datetime.datetime.now().isoformat(),
            "cover_letter": cover_letter_text
        })
        
    print("--- [Agent 3] Application Generation Complete ---")
    return {"application_results": results}