from langchain_community.document_loaders import PyPDFLoader, CSVLoader #pdf file ke text ko read krna page by page 
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
import os #yeh python ka built in module hai file and folder ke sath kaam krne ke liye 

# Load all PDFs from the data/ folder
docs = []
data_dir = "data"

for filename in os.listdir(data_dir): #yeh ek for loop hai jo folder ki andar ki files pr ek ek krke chlayega
    file_path = os.path.join(data_dir, filename)#yeh actual path bnati hai pdf file ka 

    if filename.endswith(".pdf"):
        loader = PyPDFLoader(file_path)#us file ko read krna and hr page ek document object bna deta hai
        docs.extend(loader.load())#docs.extend(...) mtlb saare docs list mei jod do, Document(page1)

    elif filename.endswith(".csv"):
        loader = CSVLoader(file_path)
        docs.extend(loader.load())

embedding = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

# Create fresh DB
vectordb = Chroma.from_documents(documents=docs, embedding=embedding, persist_directory="db")

vectordb.persist() #yeh chromadb jo hai usse permanent save kr deti hai 
print("✅ All PDFs,csv ingested successfully.")
