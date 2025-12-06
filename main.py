from fastmcp import FastMCP
import random
import json

# Create the FASTMCP server instance
mcp = FastMCP("Simple Calculator Server")

# Tool: Add 2 numbers
@mcp.tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers.
    Args:
        a (int): The first number
        b (int): The second number
    
    Returns:
        int: The sum of a+b
    
    """
    return a + b

# Tool: Generate a random number
@mcp.tool
def random_number(min_val: int=1, max_val: int=100) -> int:
    """ Generate a random number within a range. 
    
    Args:
        min_val (int): Minimum value of the range (default 1)
        max_val (int): Maximum value of the range (default 100)

    Returns:
        A random integer between min_val and max_val.
    """
    return random.randint(min_val, max_val)

# Resource: Server Information
@mcp.resource("info://server")
def server_info() -> str:

    """ Get information about this server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A simple server that provides addition and random number generation tools.",
        "tools": ["add_numbers", "random_number"],
        "author": "Test User"
    }
    return json.dumps(info, indent=2)

# Start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)