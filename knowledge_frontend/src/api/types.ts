// src/api/types.ts

// ==============================================================================
// Base Models for Graph and Knowledge
// ==============================================================================

export interface GraphNode {
  id: string;
  name: string;
  description: string;
  source: string;
}

export interface GraphEdge {
  source: string; // ID of the source node
  target: string; // ID of the target node
  label: string;
}

export interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}

// ==============================================================================
// API Schemas for /ingest Endpoint
// ==============================================================================

export interface IngestResponse {
  message: string;
  task_id: string;
}

export interface IngestStatusUpdate {
  status: string;
  progress: number; // Represents 0.0 to 1.0
}

// ==============================================================================
// API Schemas for /add Endpoint
// ==============================================================================

export interface AddKnowledgeRequest {
  text: string;
  target_node_id: string;
}

export interface AddKnowledgeResponse {
  success: boolean;
  message: string;
  created_subgraph: GraphData;
}

// ==============================================================================
// API Schemas for /questions Endpoint
// ==============================================================================

export interface QuestionRequest {
  question: string;
}

export interface AnswerComparison {
  rag_only: string;
  kg_only: string;
  hybrid: string;
}

export interface QuestionResponse {
  // Assuming the main 'answer' is the hybrid one, and we also get the comparison.
  // The original handover doc mentioned all three answers as part of the response.
  answer: string; // The primary 'hybrid' answer
  comparison: AnswerComparison; // The detailed comparison object
  relevant_subgraph: GraphData;
  suggested_enhancements: string;
}
export interface QuestionResponse {
  answers: AnswerComparison; // Changed from 'comparison' to 'answers' to match the backend
  relevant_subgraph: GraphData;
  suggested_enhancements: string;
}