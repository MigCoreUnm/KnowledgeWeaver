from fastapi import APIRouter, HTTPException, Body
from app.services.knowledge_service import knowledge_service
from app.models.schemas import (
    AddKnowledgeRequest, 
    AddKnowledgeResponse,
    GraphData
)

router = APIRouter()

@router.post("/add", response_model=AddKnowledgeResponse)
async def add_knowledge(request: AddKnowledgeRequest = Body(...)):
    """
    Adds a new piece of knowledge to the database and links it to an existing node.
    """
    if not request.text or not request.target_node_id:
        raise HTTPException(status_code=400, detail="Text and target_node_id are required.")

    # Call the service to perform the core logic
    created_subgraph_data = knowledge_service.add_knowledge(
        text=request.text,
        target_node_id=request.target_node_id
    )

    return AddKnowledgeResponse(
        success=True,
        message="Knowledge successfully added and linked.",
        created_subgraph=GraphData(**created_subgraph_data)
    )

from app.models.schemas import (
    QuestionRequest, 
    QuestionResponse,
    AnswerComparison,
    GraphData
)

@router.post("/questions", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest = Body(...)):
    """
    Asks a question to the knowledge base and returns a comparative answer.
    """

    if not request.question:
        raise HTTPException(status_code=400, detail="A question is required.")

    query_result = await knowledge_service.query(request.question)
    
    return QuestionResponse(
        answers=AnswerComparison(**query_result['answers']),
        relevant_subgraph=GraphData(**query_result['relevant_subgraph']),
        suggested_enhancements=query_result['suggested_enhancements']
    )
