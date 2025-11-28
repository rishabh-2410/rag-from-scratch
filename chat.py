from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv

from openai import OpenAI


# Parse a .env file.
# Takes various parameters like file path of .env etc
load_dotenv()

# Create a new openai client
client = OpenAI()

# Create a new embedding model
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)


# Vector DB
vector_db = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    collection_name="vector_store",
    embedding=embedding_model,
    check_compatibility=False
)


# User query
query = input("> ")

 
# Perform vector similarity search in the DB for given user query
search_results = vector_db.similarity_search(
    query=query
)


# Context for the LLM
context = "\n\n".join(
    [f"Page Content: {result.page_content}\nPage Number: {result.metadata.get('page_label')}\nFile Location: {result.metadata.get('source')}" for result in search_results]
)

SYSTEM_PROMPT = f"""
    You are a helpful AI Assistant who answers user query based on the 
    available context retrieved from a PDF file along with page_contents and 
    page number.

    You should only answer the user based on the following context and 
    navigate the user to open the right page number to know more.

    Context : {context}
"""

messages = [
    {"role": "system", "content": SYSTEM_PROMPT}, # System prompt: sets rules, context, and behavior for the model
    {"role": "user", "content": query}            # User message: the actual question sent to the assistant
]


# Make chat completion request to OpenAI
result = client.chat.completions.create(
    model="gpt-4.1",
    messages=messages,
)


print("Result from RAG pipeline: ", result.choices[0].message.content)


