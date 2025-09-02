from flask import Flask, request, render_template, jsonify
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.llms import Ollama

app = Flask(__name__)

embedding = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
db = Chroma(persist_directory="db", embedding_function=embedding)
retriever = db.as_retriever()
llm = Ollama(model="llama3.2")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    query = data.get("message")
    if not query:
        return jsonify({"response": "❌ Please enter a message."})

    try:
        docs = retriever.get_relevant_documents(query)

        # Agar docs meaningful hain
        if docs and any(len(doc.page_content.strip()) > 20 for doc in docs):
            context = "\n".join([doc.page_content for doc in docs])
            prompt = f"""
Use the following context to answer the question. If you don't find an answer in the context, you can use your general knowledge.

Context:
{context}

Question: {query}
Answer:
"""
        else:
            # Directly ask LLM
            prompt = query

        print("📨 Prompt sent to Ollama:\n", prompt)
        response = llm.invoke(prompt)
        print("✅ Response from Ollama:\n", response)

        return jsonify({"response": response})

    except Exception as e:
        print("❌ Error:", str(e))
        return jsonify({"response": "⚠️ Error getting response."})

if __name__ == "__main__":
    app.run(debug=True)
