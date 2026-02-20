from fastmcp import FastMCP
import random
from datetime import datetime

# Create MCP instance
mcp = FastMCP("Test Remote Server")

# Store random history
random_history = []

# =========================================================
# TOOLS
# =========================================================

@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """
    Add two numbers and return the result.
    """
    return a + b


@mcp.tool()
def generate_random_number(min_value: int = 0, max_value: int = 100) -> int:
    """
    Generate a random number between min_value and max_value.
    Also stores the result in random history.
    """
    number = random.randint(min_value, max_value)

    random_history.append({
        "number": number,
        "generated_at": datetime.now().isoformat()
    })

    return number


# =========================================================
# RESOURCES
# =========================================================

@mcp.resource("server://info")
def server_info():
    """
    Returns basic information about this MCP server.
    """
    return {
        "server_name": "Test Remote Server",
        "description": "Provides math tools and random number generation",
        "available_tools": ["add_numbers", "generate_random_number"],
        "timestamp": datetime.now().isoformat()
    }


@mcp.resource("server://random-history")
def random_history_resource():
    """
    Returns history of generated random numbers.
    """
    return random_history


# =========================================================
# RUN REMOTE HTTP SERVER
# =========================================================

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000
    )
