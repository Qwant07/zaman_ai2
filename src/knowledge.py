from agno.knowledge.knowledge import Knowledge
from agno.tools import tool
from agno.vectordb.chroma import ChromaDb

knowledge = Knowledge(
    name="Islam database",
    description="Islam for banking",
    vector_db=ChromaDb(
        collection="vectors", path="chromadb", persistent_client=True
    ),
)

@tool()
def add_knowledge(text: str):
    """Add new knowledge"""
    knowledge.add_content(text_content=text)