
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from rag_service import search_company_document
from tools import calculator
from csv_tool import analyze_sales

from rag_service import answer_question
# Create FastAPI application
app = FastAPI(
    title="SmartOps AI API",
    description="Backend APIs for SmartOps AI Assistant",
    version="1.0.0"
)

# CSV file location
BASE_DIR = Path(__file__).resolve().parent
SALES_FILE = BASE_DIR / "sales.csv"


# Request structure for calculator
class CalculationRequest(BaseModel):
    expression: str = Field(min_length=1, max_length=100)
    
class DocumentSearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=500)
    collection_name: str = Field(min_length=1, max_length=100)

class AskRequest(BaseModel):
    query: str = Field(min_length=1, max_length=500)
    collection_name: str = Field(min_length=1, max_length=100)
# 1. Health Check API
@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "SmartOps AI Backend is running"
    }


# 2. Calculator API
@app.post("/calculate")
def calculate(request: CalculationRequest):

    try:
        result = calculator(request.expression)

        return {
            "status": "success",
            "expression": request.expression,
            "result": result
        }

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid calculation expression"
        )


# 3. Sales Analysis API
@app.get("/sales")
def sales_analysis():

    try:
        result = analyze_sales(str(SALES_FILE))

        return {
            "status": "success",
            "sales_analysis": result
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to analyze sales data"
        )
@app.post("/search-document")
def search_document(request: DocumentSearchRequest):

    result = search_company_document(
        request.query,
        request.collection_name
    )

    if result.startswith("Document search failed:"):
        raise HTTPException(
            status_code=500,
            detail=result
        )

    return {
        "status": "success",
        "query": request.query,
        "collection_name": request.collection_name,
        "retrieved_information": result
    }
@app.post("/ask")
def ask_question_api(request: AskRequest):

    try:
        answer = answer_question(
            request.query,
            request.collection_name
        )

        if answer.startswith("Document search failed:"):
            raise HTTPException(
                status_code=500,
                detail=answer
            )

        return {
            "status": "success",
            "question": request.query,
            "answer": answer
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate answer"
        )