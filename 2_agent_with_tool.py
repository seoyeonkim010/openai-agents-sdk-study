import asyncio

from pydantic import BaseModel
from agents import Agent, Runner, function_tool

@function_tool
def semiconductor_test_fun_fact() -> str:
    """Return a short semiconductor test fact."""
    return "A chip can pass functional testing but fail parametric testing."

agent = Agent(
    name = "Semiconductor test data analytics tutor",
    instructions = "Answer semiconductor test questions clearly. Use semiconductor_test_fun_fact when it helps.",
    model = "gpt-6.1-terra",
    tools = [semiconductor_test_fun_fact]
)

async def main() -> None:
    result = await Runner.run(agent, "Tell me something surprising about chip testing.")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())