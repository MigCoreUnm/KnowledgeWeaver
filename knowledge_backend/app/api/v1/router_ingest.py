import os
import shutil
import zipfile
import io
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, BackgroundTasks, HTTPException
from llama_index.core import Document, SimpleDirectoryReader

from app.services.knowledge_service import knowledge_service
from app.models.schemas import IngestResponse

router = APIRouter()

# Define a root directory for temporary extraction
TEMP_DIR = Path("./temp_zip_extractions")

def process_zip_in_background(file_contents: bytes, task_id: str):
    """
    The background task that unzips, loads docs, and triggers the indexing service.
    """
    # Create a unique directory for this specific task's extracted files
    extract_path = TEMP_DIR / task_id
    extract_path.mkdir(parents=True, exist_ok=True)
    
    print(f"Task {task_id}: Unzipping file to {extract_path}...")
    
    try:
        # Unzip the file contents from memory
        with zipfile.ZipFile(io.BytesIO(file_contents), "r") as zip_ref:
            zip_ref.extractall(extract_path)
        
        print(f"Task {task_id}: Unzipping complete. Loading documents with LlamaIndex...")

        # --- THIS IS THE CRITICAL NEXT STEP ---
        # Load all documents from the extraction directory
        loader = SimpleDirectoryReader(str(extract_path), recursive=True)
        documents = loader.load_data()
        
        if not documents:
            print(f"Task {task_id}: No documents found in the zip file.")
            return

        # Trigger the main ingestion logic from the knowledge service
        knowledge_service.build_indexes_from_docs(documents)
        
    except Exception as e:
        # In a real app, you'd have more robust error logging here
        print(f"Task {task_id}: An error occurred during processing: {e}")
        
    finally:
        # Clean up the temporary directory after processing is complete
        print(f"Task {task_id}: Cleaning up temporary directory.")
        shutil.rmtree(extract_path)


@router.post("/ingest", response_model=IngestResponse)
async def ingest_from_zip(
    background_tasks: BackgroundTasks, 
    file: UploadFile = File(...) # Changed to accept a single file
):
    """
    Endpoint to upload a single zip file and start the ingestion process.
    """
    # Validate that the uploaded file is a zip file
    if not file.filename.endswith('.zip'):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a .zip file.")

    # Generate a unique task ID for this upload
    task_id = "task_" + os.urandom(8).hex()
    
    # Read the file contents into memory to pass to the background task
    # This is necessary because the UploadFile object is not available after the request ends
    zip_contents = await file.read()
    
    # Add the processing function to background tasks
    background_tasks.add_task(process_zip_in_background, zip_contents, task_id)
    
    return IngestResponse(
        message="Zip file ingestion started in the background.",
        task_id=task_id
    )