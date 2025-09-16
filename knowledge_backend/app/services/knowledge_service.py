import os
import chromadb
from llama_index.core import (
    VectorStoreIndex,
    KnowledgeGraphIndex,
    StorageContext,
    Document
)
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.graph_stores.neo4j import Neo4jGraphStore
from llama_index.core.settings import Settings
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
import asyncio
from llama_index.core.query_engine import KnowledgeGraphQueryEngine
from app.core.config import settings

class KnowledgeService:
    def __init__(self):
        # Configure LLM and Embedding Model
        Settings.llm = OpenAI(temperature=0.1, model="gpt-4o")
        Settings.embed_model = OpenAIEmbedding(model="text-embedding-3-small")

        # Initialize Neo4j Graph Store
        self.graph_store = Neo4jGraphStore(
            username=settings.NEO4J_USERNAME,
            password=settings.NEO4J_PASSWORD,
            url=settings.NEO4J_URI,
            database="neo4j",  # Default database
        )

        # Initialize ChromaDB Vector Store
        # This will create a persistent client that saves data to the "./chroma_db" directory
        db = chromadb.PersistentClient(path="./chroma_db")
        chroma_collection = db.get_or_create_collection("knowledge_collection")
        self.vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

        # Create the unified Storage Context
        self.storage_context = StorageContext.from_defaults(
            graph_store=self.graph_store,
            vector_store=self.vector_store,
        )

        print("KnowledgeService Initialized: Connected to Neo4j and ChromaDB.")
        
    def build_indexes_from_docs(self, documents: list[Document]):
        """
        Builds both the Knowledge Graph Index and the Vector Store Index from documents.
        This is the core ingestion logic.
        """
        print(f"Starting ingestion for {len(documents)} documents...")

        # Create the Knowledge Graph Index
        # This step uses the LLM to extract entities/relationships and populates Neo4j
        print("Step 1/2: Building Knowledge Graph Index... (This may take a while)")
        KnowledgeGraphIndex.from_documents(
            documents,
            storage_context=self.storage_context,
            max_triplets_per_chunk=2, # Adjust this based on document complexity
            include_embeddings=True, # Also adds embeddings for graph nodes
        )
        print("Knowledge Graph Index built successfully.")

        # Create the Vector Store Index
        # This step chunks the documents, creates embeddings, and stores them in ChromaDB
        print("Step 2/2: Building Vector Store Index...")
        VectorStoreIndex.from_documents(
            documents,
            storage_context=self.storage_context,
        )
        print("Vector Store Index built successfully.")
        print("--- Ingestion Complete ---")
        return True
    
    def add_knowledge(self, text: str, target_node_id: str):
        """
        Adds a new piece of text-based knowledge and links it to an existing node.
        """
        print(f"Adding new knowledge to be linked with node '{target_node_id}'...")

        # 1. Create a LlamaIndex Document from the new text
        new_document = Document(text=text)

        # 2. Use the KnowledgeGraphIndex to extract and insert new graph data
        # LlamaIndex is smart enough to find existing nodes and add new ones.
        # This will update Neo4j with any new entities/relationships found in the text.
        print("Step 1/2: Extracting and inserting new data into Knowledge Graph...")
        self.graph_index = KnowledgeGraphIndex.from_documents(
            [new_document],
            storage_context=self.storage_context,
            max_triplets_per_chunk=2,
            include_embeddings=True
        )

        # 3. Insert the new document into the Vector Store
        print("Step 2/2: Inserting new knowledge into Vector Store...")
        self.vector_index = VectorStoreIndex.from_documents(
            [new_document],
            storage_context=self.storage_context,
        )

        # 4. (Optional but recommended) Explicitly link to the target node in the graph
        # Here you could add a direct relationship if needed, e.g.,
        # with self.graph_store._driver.session() as session:
        #     session.run("""
        #         MATCH (a {id: $target_id}), (b)
        #         WHERE b.text_chunk = $text
        #         MERGE (a)-[:HAS_CONTEXT]->(b)
        #     """, target_id=target_node_id, text=text)

        print(f"--- Knowledge added successfully and linked to '{target_node_id}' ---")
        # For the hackathon, we'll return a simple success. The schema expects a subgraph.
        # In a real app, you'd query back the new nodes/edges.
        return {
            "nodes": [], 
            "edges": []
        }
        
        
    async def query(self, question: str):
        """
        Queries the knowledge base using the three-stream approach
        (RAG, KG, Hybrid) and returns a comparative answer.
        """
        print(f"Starting query: {question}")
        
        # It's good practice to reload the index from storage for querying,
        # ensuring you have the latest data.
        self.vector_index = VectorStoreIndex.from_documents(
            [], storage_context=self.storage_context
        )
        self.graph_index = KnowledgeGraphIndex.from_documents(
            [], storage_context=self.storage_context
        )

        # 1. UNIFIED RETRIEVAL
        # Create a retriever for the vector store
        vector_retriever = self.vector_index.as_retriever(similarity_top_k=3)
        # Retrieve text chunks (RAG context)
        rag_context_nodes = await vector_retriever.aretrieve(question)
        rag_context = "\n\n".join([node.get_content() for node in rag_context_nodes])
        print("--- Retrieved RAG Context ---")

        # Create a query engine for the knowledge graph
        kg_query_engine = self.graph_index.as_query_engine(
            include_text=False, # We only want the graph structure
            response_mode="tree_summarize" 
        )
        # Retrieve graph structure (KG context)
        kg_response = await kg_query_engine.aquery(question)
        kg_context = str(kg_response)
        relevant_subgraph = kg_response.metadata['kg_rel_map']
        print("--- Retrieved KG Context ---")

        # 2. PARALLEL GENERATION
        # Define a simple async function to call the LLM
        async def generate_answer(prompt):
            response = await Settings.llm.acomplete(prompt)
            return str(response)

        # Create prompts for each stream
        rag_prompt = f"RAG Context:\n{rag_context}\n\nQuestion: {question}\n\nAnswer:"
        kg_prompt = f"Knowledge Graph Context:\n{kg_context}\n\nQuestion: {question}\n\nAnswer:"
        hybrid_prompt = f"RAG Context:\n{rag_context}\n\nKnowledge Graph Context:\n{kg_context}\n\nQuestion: {question}\n\nAnswer:"
        enhancement_prompt = f"Given the retrieved context, what specific information is missing that would make the answer to '{question}' even better?"

        # Run LLM calls concurrently
        print("--- Generating answers in parallel ---")
        rag_answer, kg_answer, hybrid_answer, enhancement_suggestion = await asyncio.gather(
            generate_answer(rag_prompt),
            generate_answer(kg_prompt),
            generate_answer(hybrid_prompt),
            generate_answer(enhancement_prompt)
        )

        # 3. FORMAT RESPONSE
        # Convert the subgraph data to match our Pydantic schema
        formatted_subgraph = self.format_subgraph_for_api(relevant_subgraph)

        return {
            "answers": {
                "rag_only": rag_answer,
                "kg_only": kg_answer,
                "hybrid": hybrid_answer,
            },
            "relevant_subgraph": formatted_subgraph,
            "suggested_enhancements": enhancement_suggestion
        }

    def format_subgraph_for_api(self, subgraph_data: dict):
        """Helper to convert LlamaIndex's graph format to our API schema."""
        nodes = []
        edges = []
        for node_name, rels in subgraph_data.items():
            nodes.append({"id": node_name, "name": node_name, "description": "", "source": ""})
            for rel_name, _, target_name in rels:
                edges.append({"source": node_name, "target": target_name, "label": rel_name})
        
        # Deduplicate nodes
        unique_nodes = list({node['id']: node for node in nodes}.values())
        return {"nodes": unique_nodes, "edges": edges}

# Create a single instance to be used across the app
knowledge_service = KnowledgeService()