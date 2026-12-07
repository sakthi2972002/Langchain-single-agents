import os
import requests
import streamlit as st
from dotenv import load_dotenv, find_dotenv


from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_community.tools.tavily_search import TavilySearchResults

load_dotenv(find_dotenv())

openai_api_key = os.getenv("OPENAI_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

# Create Tavily search tool
search_tool = TavilySearchResults(
    max_results=2
)

# Create LLM
llm = ChatOpenAI(
    model="gpt-5-nano",
    temperature=0,
    api_key=openai_api_key
)

system_prompt = """
You are a helpful AI assistant.

You have access to web search tools.
Use them whenever current or external information is required.

When answering, explain which tool you used and identify the source
websites when the tool results provide that information.
Do not invent sources.
"""

# IMPORTANT: Pass the tool here
tools = [search_tool]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt
)

response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Find the capital of India and then find its current weather."
        }
    ]
})

print(response["messages"][-1].content)