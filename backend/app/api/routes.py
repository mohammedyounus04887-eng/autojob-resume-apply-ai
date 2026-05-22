from fastapi import APIRouter, UploadFile, File, HTTPException
from pypdf import PdfReader
from io import BytesIO

router = APIRouter()


@router.post("/upload-resume")
async def upload_resume(
    file: UploadFile = File(...),
    thread_id: str = "default_user_session"
):
    try:
        pdf_bytes = await file.read()
        reader = PdfReader(BytesIO(pdf_bytes))

        resume_text = ""

        for page in reader.pages:
            text = page.extract_text()
            if text:
                resume_text += text + "\n"

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from this PDF"
            )

        return {
            "success": True,
            "thread_id": thread_id,
            "filename": file.filename,
            "resume_text_preview": resume_text[:1200],
            "jobs_found": [],
            "message": "Resume parsed successfully. No jobs searched yet."
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Resume upload failed: {str(e)}"
        )


@router.post("/approve-jobs")
async def approve_jobs(data: dict):
    return {
        "success": True,
        "message": "Jobs approved successfully",
        "data": data
    }