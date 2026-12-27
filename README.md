# MCP-AgenticAI
This is my first agent with mcp

python3 -m venv venv - create a virtual env for python3
source venv/bin/activate - activate that venv

Agent development kit (ADK)- openai
crewai
Langchain
Open AI agent SDK

LLM+tool = Agent (this is what we build) = Langgraph

and if multiple agents required then it became langchain

tools = run on either on local or any server

MCP = llm needs protocol to connect with the tools (gamma and others)

Langchain vs lang graph

Temperature value in agent = much higher value value is 0 to 1

package called sub process in python - you can run commands e.g - docker ps

MCP server - model context server

fast mcp package is to be installed

inside mcp servers tools 

from fastmcp import FastMCP (fastmcp is the class)
import subprocess

mcp ( here mcp is the object)

mcp server and mcp agent difference

https://docs.langchain.com/oss/python/langchain/mcp/tools = mcp tools

https://docs.langchain.com/oss/deepagents/code/mcp-tools

MCP server gives tools
MCP client requests 

------

from langchain_mcp_adapters.client import MultiServerMCPClient - this had some version issues so run below and then run 
python agent_with_mcp.py 


pip uninstall -y fastmcp-slim && pip install "fastmcp==2.14.5" "mcp==1.26.0"

