import sys
import os

# Ensure the parent directory is in the path so we can import our rag service
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from app.services.rag import add_security_document

# Core security standards embedded directly to guarantee offline reliability
SECURITY_STANDARDS = {
    "NIST_SP_800_38D_AES_GCM": """
    NIST Special Publication 800-38D.
    Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC.
    For symmetric encryption, algorithms like AES must use authenticated encryption modes such as GCM. 
    Electronic Codebook (ECB) mode is critically vulnerable and heavily discouraged. ECB encrypts identical plaintext blocks into identical ciphertext blocks, failing to hide data patterns.
    Secure implementations must utilize a unique Initialization Vector (IV) or Nonce, and generate an authentication tag to ensure data integrity.
    """,
    
    "OWASP_A02_Cryptographic_Failures": """
    OWASP Top 10: A02:2021-Cryptographic Failures.
    Failures related to cryptography often lead to sensitive data exposure.
    Developers must ensure strong, modern cryptographic algorithms are used. 
    Never use deprecated cryptographic algorithms or hash functions (e.g., MD5, SHA1).
    Ensure cryptographic keys are not hardcoded in the source code and are managed via secure vaults.
    """
}

def seed_local_standards():
    print("Starting local document vector embedding...\n")
    
    for doc_id, text_content in SECURITY_STANDARDS.items():
        try:
            add_security_document(
                doc_id=doc_id, 
                text_content=text_content.strip(), 
                metadata={"source": "Local Baseline", "framework": "OWASP/NIST"}
            )
            print(f"Success: '{doc_id}' successfully embedded into the vector database.")
        except Exception as e:
            print(f"Error processing {doc_id}: {str(e)}")

    print("\nSeeding complete. The agent's memory is now populated and ready for offline use.")

if __name__ == "__main__":
    seed_local_standards()