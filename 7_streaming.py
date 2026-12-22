# Stream runs incrementally

# Streaming uses the same agent loop and the same state strategies. The only difference is that you consume events while the run is still happening.

# Three practical rules matter:

# Wait for the stream to finish before treating the run as settled.
# If the run pauses for approval, resolve interruptions and resume from state rather than starting a fresh user turn.
# If you cancel a stream mid-turn, resume the unfinished turn from state if you want the same turn to continue later.

import asyncio

from openai.types.responses import ResponseTextDeltaEvent

from agents import Agent, Runner


tutor_agent = Agent(
    name = "AI Agent tutor",
    instructions = "You answer AI Agent questions clearly and concisely.",
)

async def main() -> None:
    stream = Runner.run_streamed(
        tutor_agent,
        "Give me a one-sentence summary of AI Agent and its components.",
    )

    async for event in stream.stream_events():
        if event.type == "raw_response_event" and isinstance(
            event.data, ResponseTextDeltaEvent
        ):
            print(event.data.delta, end="", flush=True)

    print(f"\nFinal: {stream.final_output}")

if __name__ == "__main__":
    asyncio.run(main())

# Handle pauses and failures deliberately

# Two broad classes of non-happy-path outcomes matter:

# Runtime or validation failures such as max-turn limits, guardrail exceptions, or tool errors.
# Expected pauses such as human approval requests, where the run is intentionally interrupted and should later resume from the same state.
# Treat approvals as paused runs, not as new turns. That distinction keeps turn counts, history, and server-managed continuation IDs consistent.