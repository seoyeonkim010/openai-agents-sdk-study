import asyncio

from agents import Agent, Runner, RunConfig

semicon_agent = Agent(
    name = "Semiconductor test data analytics tutor",
    instructions = "You answer semiconductor test questions clearly and concisely.",
    model = "gpt-6.1-terra",
)

tutor_agent = Agent(
    name = "AI Agent tutor",
    instructions = "You answer AI Agent questions clearly and concisely.",
)

async def main() -> None:
    result1 = await Runner.run(semicon_agent, "Explain the difference between functional and parametric testing.")
    print(result1.final_output)

    result2 = await Runner.run(
        tutor_agent,
        "Explain AI Agent and its components in one sentence.",
        run_config=RunConfig(model="gpt-6.1-sol"),
    )
    print("\n---\n")
    print(result2.final_output)

if __name__ == "__main__":
    asyncio.run(main())