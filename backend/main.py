import os
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.document_processor import process_and_store_document
from backend.rag_pipeline import answer_question

app = FastAPI(title="RAG Backend API")

# Add CORS middleware to allow the Streamlit frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure a temporary directory exists for uploaded files
os.makedirs("temp_uploads", exist_ok=True)

class QueryRequest(BaseModel):
    question: str

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
    
    file_path = os.path.join("temp_uploads", file.filename)
    
    # Save the uploaded file temporarily
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        # Process the document and store in ChromaDB
        result_message = process_and_store_document(file_path)
        return {"message": result_message}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")
    finally:
        # Clean up the temporary file
        if os.path.exists(file_path):
            os.remove(file_path)

@app.post("/query")
async def query_document(request: QueryRequest):
    if not request.question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    
    answer = answer_question(request.question)
    return {"answer": answer}

@app.get("/")
async def root():
    return {"message": "RAG Backend is running. Use /upload to upload a PDF and /query to ask questions."}
