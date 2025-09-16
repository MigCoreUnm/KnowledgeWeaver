from fastapi import APIRouter, UploadFile, File, BackgroundTasks, HTTPException
from typing import List
from app.services.knowledge_service import knowledge_service

router = APIRouter()

def process_files_in_background(files: List[UploadFile]):
    # In a real app, you'd save files temporarily to read them
    # For now, we'll just simulate the call
    # documents = ... # Load documents from files using LlamaIndex loaders
    # knowledge_service.build_indexes_from_docs(documents)
    print(f"Processing {len(files)} files in the background.")

@router.post("/ingest")
async def ingest_documents(background_tasks: BackgroundTasks, files: List[UploadFile] = File(...)):
    if not files:
        raise HTTPException(status_code=400, detail="No files were uploaded.")
    
    # Add the processing to a background task
    background_tasks.add_task(process_files_in_background, files)
    
    return {"message": "File ingestion started in the background. Check status endpoint for progress."}

# You would also add the /ingest/status SSE endpoint logic here