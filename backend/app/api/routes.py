from fastapi import APIRouter, UploadFile, File, HTTPException, Body
from app.agents.workflow import workflow_app
from pypdf import PdfReader
from typing import List
import io
import asyncio

router = APIRouter()

def run_pipeline_sync(inputs, config):
    return workflow_app.invoke(inputs, config=config)

# --- ENDPOINT 1 ---
@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...), thread_id: str = "default_user_session"):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF format files are supported.")
    try:
        content = await file.read()
        reader = PdfReader(io.BytesIO(content))
        extracted_text = "".join([page.extract_text() or "" for page in reader.pages])
        
        config = {"configurable": {"thread_id": thread_id}}
        initial_inputs = {"resume_text": extracted_text, "preferences": {"location": "Bangalore"}}
        
        state_output = await asyncio.to_thread(run_pipeline_sync, initial_inputs, config)
        return {
            "thread_id": thread_id,
            "analysis": state_output.get("parsed_resume"),
            "found_jobs": state_output.get("job_listings", [])
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pipeline Crash: {str(e)}")

# --- ENDPOINT 2 (Make sure this is present!) ---
@router.post("/approve-jobs")
async def approve_and_submit(thread_id: str = Body(..., embed=True), approved_job_ids: List[str] = Body(...)):
    try:
        config = {"configurable": {"thread_id": thread_id}}
        await asyncio.to_thread(workflow_app.update_state, config, {"approved_job_ids": approved_job_ids})
        final_state = await asyncio.to_thread(run_pipeline_sync, None, config)
        return {
            "status": "Applications Completed",
            "results": final_state.get("application_results", [])
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Resume Action Failed: {str(e)}")