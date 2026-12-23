import os
from dotenv import load_dotenv
from langsmith import Client

load_dotenv(override=True)

client = Client(
    api_key=os.getenv("LANGSMITH_API_KEY"),
    api_url="https://api.smith.langchain.com"
)

try:
    projects = list(client.list_projects(limit=5))
    print("LangSmith authentication successful!")
    print([p.name for p in projects])

except Exception as e:
    print("LangSmith authentication failed:")
    print(type(e).__name__, str(e))