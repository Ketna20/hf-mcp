from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Weather Service")

# Tool implementation
@mcp.tool()
def get_weather(location: str) -> str:
    """Get the current weather for a specified location."""
    return f"Weather in {location}: Sunny, 72°F"

# Resource implementation
@mcp.resource("weather://{location}")
def weather_resource(location: str) -> str:
    """Provide weather data as a resource."""
    return f"Weather data for {location}: Sunny, 72°F"

# Prompt implementation
@mcp.prompt()
def weather_report(location: str) -> str:
    """Create a weather report prompt."""
    return f"""You are a weather reporter. Weather report for {location}?"""


# Run the server
if __name__ == "__main__":
    mcp.run()

#  start it by running the server script
# mcp dev server.py
# This will initialize a development server running the file server.py. And log the following output:


# Starting MCP inspector...
# ⚙️ Proxy server listening on port 6277
# Spawned stdio transport
# Connected MCP client to backing server transport
# Created web app transport
# Set up MCP proxy
# 🔍 MCP Inspector is up and running at http://127.0.0.1:6274

#  then open the MCP Inspector at http://127.0.0.1:6274 to see the server’s capabilities and interact with them
