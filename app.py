from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv

# Parse a .env file.
# Takes various parameters like file path of .env etc
load_dotenv()

# path to desired file 
pdf_path = Path(__file__).parent / "nodejs.pdf"

# create pdf loader
loader = PyPDFLoader(file_path=pdf_path)

# load documents
docs = loader.load()


# create a new text splitter for chunking 
text_splitter = RecursiveCharacterTextSplitter(
    # set config for new splitter
    chunk_size=1000,
    chunk_overlap=400,
    length_function=len,
    is_separator_regex=False,
)



# split documents into chunks
split_docs = text_splitter.split_documents(documents=docs)


# embedding model for creating vector embeddings of the chunks
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)


# create vector embeddings and store in vector DB
vector_store = QdrantVectorStore.from_documents(
    documents=split_docs,
    url="http://localhost:6333",
    collection_name="vector_store",
    embedding=embedding_model,
    check_compatibility=False # disable qdrant client version check
)

print("Indexing of data is done...")