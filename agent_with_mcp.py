from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
import asyncio

#async is something work in backend it syncs when response is asked
async def main():
    #this brings all the tools from mcp server
    client = MultiServerMCPClient(
        {
            "docker-mcp": {
                "transport": "stdio",
                "command": "python",
                "args": ["mcp-server.py"]
            },
        }
    )
    tools = await client.get_tools()    #MCP tools
    llm = ChatOllama( 
    model="gemma4", 
    temperature="0.5")

    #agent with mcp tools
    agent = create_agent(
        llm,
        tools
    )

    response = await agent.ainvoke({"messages" : [{
                'role': 'user',
                'content': "how many containers are running",
                }]})
    print(response['messages'][-1].content)

if __name__ == "__main__":
    asyncio.run(main())