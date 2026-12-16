import os
from pydantic_ai.agent import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

os.environ['Groq_Api_Key']="REDACTED"
Tavily_Api_key="REDACTED"

agent=Agent(
    'groq:openai/gpt-oss-20b',
    tools=[tavily_search_tool(Tavily_Api_key)],
    system_prompt=['were are using Tavily and groq']
)

async def Search_agent_result(query):
    result= await agent.run(query)
    return result.output