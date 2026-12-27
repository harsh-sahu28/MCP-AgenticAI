#Langchain
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain.agents import create_agent

#System package
import subprocess

SYSTEM_PROMPT = """
You are a devops expert. You can explian things in 1-2 lines max.
You do not overthink, hallucinate or keep reasoning in a loop. 
You give reason and act according to user prompt

These things you do:
1/ You tell about errors
2/ You will tell the root cause
3/ You tell about the fix or solution
"""

@tool  #decorator
def show_running_containers():

    """Tool1: Tool showing running containers"""
    result = subprocess.run(["docker", "ps"] , capture_output=True, text=True)
    return result.stdout

@tool
def show_container_logs(container_name):

    """Tool2: Tool showing container logs"""
    result = subprocess.run(["docker", "logs", container_name], capture_output=True, text=True)
    return result.stdout


llm = ChatOllama( 
     model="gemma4", 
     temperature="0.5",
     system=SYSTEM_PROMPT )  #LLM
tools = [show_running_containers, show_container_logs] #tools

agent = create_agent(llm,tools)

while True:

    user_input = input("Enter your message:\n")
    if user_input == "exit":
            break
    
    response = agent.invoke({"messages" : [{
            'role': 'user',
            'content': user_input,
            }]})

    print(response['messages'][-1].content)