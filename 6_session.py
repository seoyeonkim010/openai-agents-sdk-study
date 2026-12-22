import asyncio

from agents import Agent, Runner, SQLiteSession

agent = Agent(
    name="Conversation agent",
    instructions="A kind assistant.",
)

session = SQLiteSession("conversation_123")

async def main() -> None:
    first_turn = await Runner.run(
        agent, 
        "My name is Claire.", 
        session=session)
    print(first_turn.final_output)

    second_turn = await Runner.run(
        agent,
        "What is my name?",
        session=session)

    # Cheapest response-to-response continuation option.
    # second_turn = await Runner.run(
    #     agent,
    #     "What is my name?",
    #     previous_response_id=first_turn.last_response_id)
    
    print(second_turn.final_output)

if __name__ == "__main__":
    asyncio.run(main())