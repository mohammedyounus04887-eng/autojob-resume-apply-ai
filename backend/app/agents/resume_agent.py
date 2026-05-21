from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from app.models.schemas import ResumeAnalysis
from app.core.config import settings

llm = ChatOpenAI(model=settings.MODEL_NAME, temperature=0)

def analyze_resume(state: dict) -> dict:
    print("--- [Agent 1] Analyzing Resume Content ---")
    resume_text = state.get("resume_text", "")
    
    prompt = PromptTemplate(
        template="""
        You are a senior technical recruiter. Extract all skills, build a concise profile summary,
        and assess an objective ATS score (0-100) based on market standard metrics for the text below.
        
        Resume text:
        {resume_text}
        """,
        input_variables=["resume_text"]
    )
    
    structured_llm = llm.with_structured_output(ResumeAnalysis)
    chain = prompt | structured_llm
    
    try:
        result = chain.invoke({"resume_text": resume_text})
    except Exception as e:
        print(f"Agent 1 LLM extraction failed: {e}")
        return {"parsed_resume": {}}
    
    print("--- [Agent 1] Analysis Complete ---")
    
    # --- THE FIX: Dynamically handle dict vs object ---
    if isinstance(result, dict):
        parsed_data = result
    else:
        parsed_data = result.model_dump() if hasattr(result, 'model_dump') else {}
        
    return {"parsed_resume": parsed_data}