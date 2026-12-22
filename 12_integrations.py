# Hosted MCP server
# from agents import Agent, HostedMCPTool

# agent = Agent(
#     name="MCP assistant",
#     instructions="Use the MCP tools to answer questions.",
#     tools=[
#         HostedMCPTool(
#             tool_config={
#                 "type": "mcp",
#                 "server_label": "gitmcp",
#                 "server_url": "https://gitmcp.io/openai/codex",
#                 "require_approval": "never",
#             }
#         )
#     ],
# )

# Local MCP server
import asyncio

from agents import Agent, Runner
from agents.mcp import MCPServerStdio


async def main() -> None:
    async with MCPServerStdio(
        name="Filesystem MCP Server",
        params={
            "command": "npx",
            "args": [
                "-y",
                "@modelcontextprotocol/server-filesystem",
                "./sample_files",
            ],
        },
    ) as server:
        agent = Agent(
            name="Filesystem assistant",
            instructions="Read files with the MCP tools before answering.",
            mcp_servers=[server],
        )
        result = await Runner.run(agent, "Read the files and list them.")
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())



