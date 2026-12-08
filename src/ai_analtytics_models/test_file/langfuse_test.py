
from dotenv import load_dotenv

from langfuse import get_client
from langfuse.langchain import CallbackHandler

from langchain_groq import ChatGroq

load_dotenv()

# Initialize Langfuse
langfuse = get_client()

# Initialize callback handler
langfuse_handler = CallbackHandler()

# Initialize Groq
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Execute LLM call with tracing
response = llm.invoke(
    "Explain PostgreSQL in simple terms.",
    config={
        "callbacks": [langfuse_handler]
    }
)

print(response.content)

# Submit pending traces
langfuse.flush()
