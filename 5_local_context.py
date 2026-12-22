# Keep local context separate from model context
# The SDK lets you pass application state and dependencies into a run without sending them to the model. Use this for data like authenticated user info, database clients, loggers, and helper functions.

# The important boundary is:
# Conversation history is what the model sees.
# Run context is what your code sees.
# If the model needs a fact, put it in instructions, input, retrieval, or a tool. If only your runtime needs it, keep it in local context.

import asyncio
from dataclasses import dataclass

from agents import Agent, Runner, function_tool, RunContextWrapper

@dataclass
class UserInfo:
    name: str
    uid: int

@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo]) -> str:
    """Fetch the age of the current user."""
    return f"The user {wrapper.context.name} is 42 years old."

agent = Agent[UserInfo](
    name="Assistant",
    tools=[fetch_user_age],
)

async def main() -> None:
    result = await Runner.run(
        agent,
        "What is the age of the user?",
        context=UserInfo(name="Alice", uid=123),
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())