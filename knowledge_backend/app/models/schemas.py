from pydantic import BaseModel, Field
from typing import List, Optional

# ==============================================================================
# Base Models for Graph and Knowledge
# ==============================================================================

class GraphNode(BaseModel):
    """
    Represents a single node in the knowledge graph for frontend display.
    """
    id: str = Field(..., description="Unique identifier for the node.", example="project_alpha")
    name: str = Field(..., description="The primary name of the entity.", example="Project Alpha")
    description: str = Field(..., description="A brief summary of the entity.")
    source: str = Field(..., description="The source document where this entity was found.", example="annual_report.pdf")

class GraphEdge(BaseModel):
    """
    Represents a single relationship (edge) between two nodes.
    """
    source: str = Field(..., description="The ID of the source node.", example="person_jane_doe")
    target: str = Field(..., description="The ID of the target node.", example="project_alpha")
    label: str = Field(..., description="A label describing the relationship.", example="MANAGES")

class GraphData(BaseModel):
    """
    A container for a subgraph, including both its nodes and edges.
    """
    nodes: List[GraphNode]
    edges: List[GraphEdge]


# ==============================================================================
# API Schemas for /ingest Endpoint
# ==============================================================================

class IngestResponse(BaseModel):
    """
    Confirmation response after starting an ingestion task.
    """
    message: str = Field(..., example="File ingestion started in the background.")
    task_id: str = Field(..., description="Unique ID for tracking the ingestion task.", example="a1b2c3d4")
    
class IngestStatusUpdate(BaseModel):
    """
    Schema for Server-Sent Events (SSE) to update the client on progress.
    """
    status: str = Field(..., description="The current stage of the ingestion process.", example="Extracting entities...")
    progress: float = Field(..., description="A percentage progress value (0.0 to 1.0).", example=0.75)


# ==============================================================================
# API Schemas for /add Endpoint
# ==============================================================================

class AddKnowledgeRequest(BaseModel):
    """
    Request to add a new piece of information and link it to an existing node.
    """
    text: str = Field(..., description="The new piece of knowledge to add.", example="The budget for Project Alpha was increased by 20%.")
    target_node_id: str = Field(..., description="The ID of the node this information is most closely related to.", example="project_alpha")

class AddKnowledgeResponse(BaseModel):
    """
    Response confirming that the new knowledge was added.
    """
    success: bool = Field(..., example=True)
    message: str = Field(..., example="Knowledge successfully added and linked.")
    created_subgraph: GraphData = Field(..., description="A subgraph of any new nodes and relationships created from the text.")


# ==============================================================================
# API Schemas for /questions Endpoint
# ==============================================================================

class QuestionRequest(BaseModel):
    """
    Request model for asking a question to the knowledge base.
    """
    question: str = Field(..., description="The user's question.", example="What is the budget for Project Alpha?")

class QuestionResponse(BaseModel):
    """
    The complete response to a user's question.
    """
    answer: str = Field(..., description="The synthesized, natural language answer.")
    relevant_subgraph: GraphData = Field(..., description="A subgraph of the nodes and edges most relevant to the answer.")
    suggested_enhancements: str = Field(..., description="AI-generated suggestion for what new knowledge could improve future answers.")