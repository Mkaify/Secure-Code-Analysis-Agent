import chromadb
from chromadb.utils import embedding_functions
import os

# Define the local storage path for the database (kept out of version control)
DB_PATH = os.path.join(os.path.dirname(__file__), "../data/vector_db")

# Initialize the ChromaDB client
client = chromadb.PersistentClient(path=DB_PATH)

# Use the default, free, open-source embedding model (all-MiniLM-L6-v2)
sentence_transformer_ef = embedding_functions.DefaultEmbeddingFunction()

# Create or load the collection
collection = client.get_or_create_collection(
    name="security_standards",
    embedding_function=sentence_transformer_ef
)

def add_security_document(doc_id: str, text_content: str, metadata: dict = None):
    """
    Chunks and adds a piece of security documentation to the vector database.
    """
    if metadata is None:
        metadata = {"source": "unknown"}
        
    # In a production app, you'd chunk long texts. For now, we add the whole block.
    collection.add(
        documents=[text_content],
        metadatas=[metadata],
        ids=[doc_id]
    )
    return f"Document '{doc_id}' successfully embedded."

def retrieve_guidelines(query_text: str, n_results: int = 2) -> list[str]:
    """
    Searches the database for the most relevant security standards based on the input code.
    """
    results = collection.query(
        query_texts=[query_text],
        n_results=n_results
    )
    
    # Extract and return the matched document texts
    if results['documents'] and len(results['documents'][0]) > 0:
        return results['documents'][0]
    return []



# --- Quick Local Test ---
if __name__ == "__main__":
    # 1. Feed the brain some knowledge
    add_security_document(
        doc_id="NIST_AES_GCM", 
        text_content="NIST recommends using AES in Galois/Counter Mode (GCM) for authenticated encryption. Electronic Codebook (ECB) mode is heavily discouraged as it fails to hide data patterns.",
        metadata={"source": "NIST SP 800-38D"}
    )
    
    # 2. Ask it a question based on vulnerable code
    vulnerable_code = "cipher = AES.new(key, AES.MODE_ECB)"
    retrieved_info = retrieve_guidelines(vulnerable_code)
    
    print("Code submitted:", vulnerable_code)
    print("Retrieved Standard:", retrieved_info)