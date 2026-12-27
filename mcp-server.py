from fastmcp import FastMCP
import subprocess

mcp = FastMCP("Docker MCP server") #instance

@mcp.tool  #decorator
def show_running_containers():

    """Tool1: Tool showing running containers"""
    result = subprocess.run(["docker", "ps"] , capture_output=True, text=True)
    return result.stdout

@mcp.tool
def show_container_logs(container_name):

    """Tool2: Tool showing container logs"""
    result = subprocess.run(["docker", "logs", container_name], capture_output=True, text=True)
    return result.stdout

if __name__ == "__main__":
    mcp.run()