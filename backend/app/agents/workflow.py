from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver  # <--- Required to pause the graph
from typing import TypedDict, List, Dict, Any, Optional

class AgentState(TypedDict):
    resume_text: Optional[str]
    preferences: Optional[Dict[str, Any]]
    parsed_resume: Optional[Dict[str, Any]]
    job_listings: Optional[List[Dict[str, Any]]]
    approved_job_ids: Optional[List[str]]
    application_results: Optional[List[Dict[str, Any]]]

# Import the functional nodes safely
from app.agents.resume_agent import analyze_resume
from app.agents.search_agent import search_jobs
from app.agents.apply_agent import auto_apply
from app.agents.tracking_agent import update_dashboard

# Build the state machine
workflow = StateGraph(AgentState)

# Define our 4 core Agent Nodes
workflow.add_node("resume_parser", analyze_resume)
workflow.add_node("job_searcher", search_jobs)
workflow.add_node("auto_applier", auto_apply)
workflow.add_node("dashboard_tracker", update_dashboard)

# Establish directed edge path routing rules
workflow.set_entry_point("resume_parser")
workflow.add_edge("resume_parser", "job_searcher")
workflow.add_edge("job_searcher", "auto_applier")
workflow.add_edge("auto_applier", "dashboard_tracker")
workflow.add_edge("dashboard_tracker", END)

# --- THE FIX: Memory Checkpointer ---
# We initialize a memory saver to hold the graph state while it waits for human approval
memory = MemorySaver()

# We set the breakpoint (interrupt) inside the compile method!
workflow_app = workflow.compile(
    checkpointer=memory,
    interrupt_after=["job_searcher"]  # <--- Halts execution immediately after Agent 2 finishes
)