import os
import requests
from bs4 import BeautifulSoup
import cohere
from qdrant_client import QdrantClient
from qdrant_client.http import models
from dotenv import load_dotenv
import time
import logging
from typing import List, Dict, Any
import urllib.parse
import uuid

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Initialize Cohere client
cohere_api_key = os.getenv("COHERE_API_KEY")
if not cohere_api_key:
    raise ValueError("COHERE_API_KEY environment variable is not set")

co = cohere.Client(cohere_api_key)

# Initialize Qdrant client
qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")

if qdrant_url and qdrant_api_key and qdrant_url.strip() and qdrant_api_key.strip():
    client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key)
    logger.info("Connected to Qdrant cloud instance")
else:
    # Fallback to localhost or in-memory
    try:
        client = QdrantClient(":memory:")
        client.get_collections()
        logger.info("Using in-memory Qdrant storage for testing")
    except Exception:
        client = QdrantClient(host="localhost", port=6333)
        logger.info("Connected to local Qdrant instance")

# ------------------------ URL Retrieval ------------------------
def get_all_urls() -> List[str]:
    """
    Return the list of all documentation URLs.
    """
    urls = [
        "https://physicalhumanoidaitextbook.vercel.app/docs/introduction/intro",
        "https://physicalhumanoidaitextbook.vercel.app/docs/ros2-foundations/module-1-ros2",
        "https://physicalhumanoidaitextbook.vercel.app/docs/simulation/module-2-simulation",
        "https://physicalhumanoidaitextbook.vercel.app/docs/hardware-basics/module-3-hardware",
        "https://physicalhumanoidaitextbook.vercel.app/docs/vla-systems/module-4-vla-foundations",
        "https://physicalhumanoidaitextbook.vercel.app/docs/advanced-ai-control/module-5-advanced-ai",
        "https://physicalhumanoidaitextbook.vercel.app/docs/humanoid-design/module-6-humanoid-design",
        "https://physicalhumanoidaitextbook.vercel.app/docs/appendix/glossary"
    ]
    logger.info(f"Using {len(urls)} predefined URLs")
    return urls

# ------------------------ Text Extraction ------------------------
def extract_text_from_url(url: str) -> Dict[str, Any]:
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        for script in soup(["script", "style"]):
            script.decompose()

        # Extract main content
        content_selectors = [
            'main div[class*="docItem"]',
            'article',
            'main',
            'div[class*="container"]',
            'div[class*="content"]',
            'div[class*="doc"]',
            'div[class*="markdown"]',
            'div'
        ]

        text_content = ""
        for selector in content_selectors:
            elements = soup.select(selector)
            if elements:
                for element in elements:
                    text_content = element.get_text(separator=' ', strip=True)
                    if len(text_content) > 100:
                        break
                if text_content and len(text_content) > 100:
                    break

        if not text_content:
            text_content = soup.get_text(separator=' ', strip=True)

        title = soup.find('title')
        title = title.text.strip() if title else "Unknown Title"

        metadata = {
            'url': url,
            'title': title,
            'module': extract_module_from_url(url),
            'section': extract_section_from_url(url)
        }

        logger.info(f"Extracted text from {url}: {len(text_content)} characters")
        return {'text': text_content, 'metadata': metadata}

    except requests.RequestException as e:
        logger.error(f"Failed to extract from {url}: {e}")
        return {'text': "", 'metadata': {'url': url, 'title': "Error", 'module': "Unknown", 'section': "Unknown"}}

def extract_module_from_url(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    path_parts = parsed.path.split('/')
    for part in path_parts:
        if 'module' in part.lower():
            return part
        if 'intro' in part.lower():
            return 'introduction'
    return 'unknown_module'

def extract_section_from_url(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    path_parts = parsed.path.split('/')
    for part in reversed(path_parts):
        if part and part != 'docs':
            return part
    return 'unknown_section'

# ------------------------ Chunking ------------------------
def chunk_text(text: str) -> List[Dict[str, Any]]:
    if not text.strip():
        return []
    paragraphs = text.split('\n\n')
    chunks = []
    chunk_id = 0
    for paragraph in paragraphs:
        paragraph = paragraph.strip()
        if len(paragraph) > 50:
            chunks.append({'id': str(uuid.uuid4()), 'text': paragraph, 'token_count': len(paragraph.split())})
            chunk_id += 1
    logger.info(f"Created {len(chunks)} chunks from text")
    return chunks

# ------------------------ Embedding ------------------------
def embed(chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    if not chunks:
        return []

    texts = [chunk['text'] for chunk in chunks]
    try:
        response = co.embed(texts=texts, model="embed-multilingual-v2.0", input_type="search_document")
        embeddings = response.embeddings
        embedded_chunks = []
        for i, chunk in enumerate(chunks):
            embedded_chunks.append({
                'id': chunk['id'],
                'text': chunk['text'],
                'embedding': embeddings[i],
                'metadata': chunk.get('metadata', {}),
                'token_count': chunk.get('token_count', 0)
            })
        logger.info(f"Generated embeddings for {len(embedded_chunks)} chunks")
        return embedded_chunks
    except Exception as e:
        logger.error(f"Error generating embeddings: {e}")
        for chunk in chunks:
            chunk['embedding'] = []
        return chunks

# ------------------------ Qdrant Collection ------------------------
def create_collection(collection_name: str = "rag_embedding") -> bool:
    try:
        collections = client.get_collections()
        collection_names = [c.name for c in collections.collections]
        if collection_name in collection_names:
            logger.info(f"Collection '{collection_name}' already exists")
            return True

        vector_size = 768
        try:
            test_embedding = co.embed(texts=["test"], model="embed-multilingual-v2.0", input_type="search_document")
            vector_size = len(test_embedding.embeddings[0])
        except Exception:
            pass

        client.create_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE)
        )
        logger.info(f"Created collection '{collection_name}' with {vector_size}-dimension vectors")
        return True
    except Exception as e:
        logger.error(f"Error creating collection '{collection_name}': {e}")
        return False

# ------------------------ Save to Qdrant ------------------------
def save_chunks_to_qdrant(chunks: List[Dict[str, Any]], collection_name: str = "rag_embedding") -> bool:
    if not chunks:
        logger.warning("No chunks to save to Qdrant")
        return True

    valid_chunks = [chunk for chunk in chunks if chunk.get('embedding')]
    if not valid_chunks:
        logger.warning("No valid chunks with embeddings")
        return True

    try:
        points = []
        for chunk in valid_chunks:
            points.append(models.PointStruct(
                id=chunk['id'],
                vector=chunk['embedding'],
                payload={
                    'text': chunk['text'],
                    'url': chunk['metadata'].get('url', ''),
                    'title': chunk['metadata'].get('title', ''),
                    'module': chunk['metadata'].get('module', ''),
                    'section': chunk['metadata'].get('section', ''),
                    'token_count': chunk['token_count']
                }
            ))
        client.upsert(collection_name=collection_name, points=points)
        logger.info(f"Saved {len(valid_chunks)} chunks to Qdrant collection '{collection_name}'")
        return True
    except Exception as e:
        logger.error(f"Failed to save chunks: {e}")
        return False

# ------------------------ Main Pipeline ------------------------
def main():
    logger.info("Starting RAG Embedding & Vector Storage Pipeline")
    collection_name = "rag_embedding"
    if not create_collection(collection_name):
        logger.error("Failed to create Qdrant collection. Exiting.")
        return

    urls = get_all_urls()
    all_embedded_chunks = []

    for i, url in enumerate(urls):
        logger.info(f"Processing URL {i+1}/{len(urls)}: {url}")
        content = extract_text_from_url(url)
        if not content['text']:
            continue

        chunks = chunk_text(content['text'])
        for chunk in chunks:
            chunk['metadata'] = content['metadata']

        embedded_chunks = embed(chunks)
        all_embedded_chunks.extend(embedded_chunks)
        time.sleep(0.5)

    if all_embedded_chunks:
        save_chunks_to_qdrant(all_embedded_chunks, collection_name)
    logger.info("Pipeline completed.")

if __name__ == "__main__":
    main()
