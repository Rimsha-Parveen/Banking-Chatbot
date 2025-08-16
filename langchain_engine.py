import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load .env variables
load_dotenv()

# Get API key from environment
groq_api_key = os.getenv("GROQ_API_KEY")

# Check if API key is missing
if not groq_api_key:
    raise ValueError("❌ GROQ_API_KEY not found. Please set it in your .env file.")

# Create ChatGroq instance
try:
    chat = ChatGroq(
        groq_api_key=groq_api_key,   # ✅ Correct parameter name
        model_name="gemma-7b-it"     # ✅ Correct parameter for model
    )
except Exception as e:
    raise RuntimeError(f"❌ Failed to connect to Groq API: {e}")

# Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful banking assistant. You can answer queries about loans, accounts, EMI, eligibility, etc."),
    ("user", "{question}")
])

# Build chain
chain = prompt | chat | StrOutputParser()

def get_chat_response(user_question):
    try:
        return chain.invoke({"question": user_question})
    except Exception as e:
        return f"⚠️ Unable to fetch response from Groq API: {e}"
