// src/api/client.ts

import {
  IngestResponse,
  AddKnowledgeRequest,
  AddKnowledgeResponse,
  QuestionRequest,
  QuestionResponse,
} from './types';

// Use an environment variable for the API base URL for flexibility.
// In your .env.local file, you would set: VITE_API_URL=http://localhost:8000
const API_BASE_URL = `${import.meta.env.VITE_API_URL || 'http://localhost:8000'}/api/v1`;

/**
 * A helper function to handle common API request logic and error handling.
 */
async function handleResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const errorData = await response.json().catch(() => ({ detail: 'An unknown error occurred.' }));
    throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
  }
  return response.json() as Promise<T>;
}

/**
 * Uploads a .zip file to the /ingest endpoint.
 * @param file The zip file to be ingested.
 * @returns A promise that resolves to the IngestResponse.
 */
export async function ingestZipFile(file: File): Promise<IngestResponse> {
  const formData = new FormData();
  formData.append('file', file); // The key 'file' must match the FastAPI parameter name.

  const response = await fetch(`${API_BASE_URL}/ingest`, {
    method: 'POST',
    body: formData,
    // Note: 'Content-Type' is set automatically by the browser for FormData.
  });

  return handleResponse<IngestResponse>(response);
}

/**
 * Adds a new piece of knowledge and links it to a target node.
 * @param request The data for the new knowledge.
 * @returns A promise that resolves to the AddKnowledgeResponse.
 */
export async function addKnowledge(request: AddKnowledgeRequest): Promise<AddKnowledgeResponse> {
  const response = await fetch(`${API_BASE_URL}/add`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(request),
  });

  return handleResponse<AddKnowledgeResponse>(response);
}

/**
 * Asks a question to the knowledge base.
 * @param request The user's question.
 * @returns A promise that resolves to the complete QuestionResponse.
 */
export async function askQuestion(request: QuestionRequest): Promise<QuestionResponse> {
  const response = await fetch(`${API_BASE_URL}/questions`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(request),
  });

  return handleResponse<QuestionResponse>(response);
}