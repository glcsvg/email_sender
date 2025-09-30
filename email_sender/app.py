from flask import Flask, request, jsonify, render_template
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.agents import initialize_agent, Tool
from langchain.memory import ConversationBufferMemory
from tools.db_tool import get_db_tool
from tools.email_tool import send_email
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# LLM
llm = ChatOpenAI(model="gpt-4", temperature=0)

# RAG retriever
embeddings = OpenAIEmbeddings()
db = FAISS.load_local("vectorstore", embeddings, allow_dangerous_deserialization=True)

def search_docs(query: str) -> str:
    retriever = db.as_retriever()
    results = retriever.get_relevant_documents(query)
    return "\n".join([doc.page_content for doc in results[:2]])

# Araçlar
tools = [
    Tool(name="Document Search", func=search_docs, description="Şirket dokümanlarında bilgi ara"),
    get_db_tool(),
    send_email
]

# Memory
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# Agent
agent = initialize_agent(tools, llm, agent="chat-conversational-react-description", memory=memory, verbose=True)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")
    response = agent.run(question)
    return jsonify({"answer": response})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
