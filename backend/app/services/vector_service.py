"""Milvus Vector Service - Vector storage and similarity search"""

from typing import List, Dict, Any, Optional
from pymilvus import connections, Collection, FieldSchema, CollectionSchema, DataType, utility

from app.utils.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class VectorService:
    """Milvus Vector Service"""

    def __init__(self):
        self.host = settings.MILVUS_HOST
        self.port = settings.MILVUS_PORT
        self.collection_name = settings.MILVUS_COLLECTION
        self.collection = None
        self._connected = False

    def connect(self) -> bool:
        """Connect to Milvus"""
        try:
            if not self._connected:
                connections.connect(
                    alias="default",
                    host=self.host,
                    port=self.port
                )
                self._connected = True
                logger.info(f"Connected to Milvus at {self.host}:{self.port}")
            return True
        except Exception as e:
            logger.error(f"Failed to connect to Milvus: {e}")
            return False

    def disconnect(self):
        """Disconnect from Milvus"""
        try:
            connections.disconnect("default")
            self._connected = False
            logger.info("Disconnected from Milvus")
        except Exception as e:
            logger.error(f"Failed to disconnect from Milvus: {e}")

    def create_collection(self, dimension: int = 1536) -> bool:
        """Create collection if not exists"""
        try:
            if not self.connect():
                return False

            if utility.has_collection(self.collection_name):
                logger.info(f"Collection {self.collection_name} already exists")
                self.collection = Collection(self.collection_name)
                return True

            # Define schema
            fields = [
                FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
                FieldSchema(name="book_id", dtype=DataType.INT64),
                FieldSchema(name="chapter_number", dtype=DataType.VARCHAR, max_length=20),
                FieldSchema(name="chunk_text", dtype=DataType.VARCHAR, max_length=65535),
                FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=dimension),
            ]

            schema = CollectionSchema(fields, description="Book chunks vector store")
            self.collection = Collection(self.collection_name, schema)

            # Create index
            index_params = {
                "metric_type": "COSINE",
                "index_type": "IVF_FLAT",
                "params": {"nlist": 128}
            }
            self.collection.create_index("embedding", index_params)

            logger.info(f"Created collection {self.collection_name}")
            return True

        except Exception as e:
            logger.error(f"Failed to create collection: {e}")
            return False

    def insert_vectors(
        self,
        book_id: int,
        chapter_numbers: List[str],
        chunk_texts: List[str],
        embeddings: List[List[float]]
    ) -> List[int]:
        """Insert vectors into collection"""
        try:
            if not self.collection:
                self.create_collection()

            self.collection.load()

            # Prepare data
            data = [
                [book_id] * len(chunk_texts),
                chapter_numbers,
                chunk_texts,
                embeddings
            ]

            result = self.collection.insert(data)
            self.collection.flush()

            logger.info(f"Inserted {len(chunk_texts)} vectors for book {book_id}")
            return result.primary_keys

        except Exception as e:
            logger.error(f"Failed to insert vectors: {e}")
            return []

    def search(
        self,
        query_embedding: List[float],
        top_k: int = 5,
        book_id: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Search similar vectors"""
        try:
            if not self.collection:
                self.create_collection()

            self.collection.load()

            # Build search parameters
            search_params = {"metric_type": "COSINE", "params": {"nprobe": 10}}

            # Build expression filter
            expression = f"book_id == {book_id}" if book_id else None

            # Search
            results = self.collection.search(
                data=[query_embedding],
                anns_field="embedding",
                param=search_params,
                limit=top_k,
                expression=expression,
                output_fields=["book_id", "chapter_number", "chunk_text"]
            )

            # Format results
            formatted_results = []
            for hits in results:
                for hit in hits:
                    formatted_results.append({
                        "id": hit.id,
                        "distance": hit.distance,
                        "book_id": hit.entity.get("book_id"),
                        "chapter_number": hit.entity.get("chapter_number"),
                        "chunk_text": hit.entity.get("chunk_text"),
                    })

            return formatted_results

        except Exception as e:
            logger.error(f"Failed to search vectors: {e}")
            return []

    def delete_by_book_id(self, book_id: int) -> bool:
        """Delete vectors by book ID"""
        try:
            if not self.collection:
                return False

            expression = f"book_id == {book_id}"
            self.collection.delete(expression)
            self.collection.flush()

            logger.info(f"Deleted vectors for book {book_id}")
            return True

        except Exception as e:
            logger.error(f"Failed to delete vectors: {e}")
            return False


# Singleton instance
vector_service = VectorService()
