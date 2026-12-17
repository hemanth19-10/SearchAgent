
import os
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

# Load environment variables
load_dotenv()

# Get API keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# Validate API keys
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY not found in .env")

# Create Tavily search tool
tavily_tool = tavily_search_tool(
    api_key=TAVILY_API_KEY
)

# Initialize AI Agent
agent = Agent(
    "groq:openai/gpt-oss-20b",
    tools=[tavily_tool],
    system_prompt=(
        "You are an intelligent web research assistant. "
        "Use Tavily to search the web and provide accurate, "
        "clear, and well-structured answers."
    )
)

# Search function
async def Search_agent_result(query):

    result = await agent.run(query)

    return result.output
