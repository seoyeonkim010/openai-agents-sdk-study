import asyncio
import json

from agents import RunHooks, Runner
from agents.run import RunConfig
from agents.sandbox import Manifest, SandboxAgent, SandboxRunConfig
from agents.sandbox.capabilities import Filesystem, Memory, Shell
from agents.sandbox.entries import File
from agents.sandbox.sandboxes.unix_local import UnixLocalSandboxClient


class ShellLogger(RunHooks):
    async def on_tool_start(self, context, agent, tool):
        if tool.name not in {"exec_command", "write_stdin"}:
            return
        args = json.loads(context.tool_arguments)
        if tool.name == "exec_command":
            print("\nCOMMAND:", args.get("cmd", ""), flush=True)
        else:
            print("\nSTDIN:", repr(args.get("chars", "")), flush=True)

    async def on_tool_end(self, context, agent, tool, result):
        if tool.name in {"exec_command", "write_stdin"}:
            # The shell tool combines stdout and stderr in its result.
            print("\nSTDOUT / STDERR:\n", result, flush=True)


# Initial workspace file.
manifest = Manifest(
    entries={"task.md": File(content=b"Create app.py with an add(a, b) function.\n")}
)

agent = SandboxAgent(
    name="Simple Sandbox Agent",
    model="gpt-6.3-astra",
    instructions=(
        "Read the workspace before working. Keep answers concise and in English. "
        "Use /opt/homebrew/bin/python3 for all Python commands and unittest runs. "
        "Only report tests as passed if they actually execute successfully. "
        "Retain useful lessons for follow-up runs."
    ),
    default_manifest=manifest,
    capabilities=[Filesystem(), Shell(), Memory()],
)

# Adding memory capability makes the agent runtime slower.

async def main():
    client = UnixLocalSandboxClient(inherit_host_environment=False)
    session = await client.create(manifest=manifest)
    try:
        # First run: read the manifest file, create code, and check it.
        async with session:
            first_result = await Runner.run(
                agent,
                "Read task.md and implement it. Check that add(2, 3) equals 5. "
                "Remember to use unittest for follow-up tests.",
                max_turns=20,
                hooks=ShellLogger(),
                run_config=RunConfig(sandbox=SandboxRunConfig(session=session)),
            )
        print(first_result.final_output)

        # Preserve both conversation history and sandbox state.
        conversation = first_result.to_input_list()
        state = client.deserialize_session_state(
            client.serialize_session_state(session.state)
        )
        conversation.append({
            "role": "user",
            "content": (
                "Read app.py created in the previous run. Identify the function "
                "you implemented and the inputs you used to verify it. "
                "Keep that function unchanged and add subtract(a, b) that "
                "returns a - b. Save the updated app.py. "
                "Using the same input pair and the testing preference from "
                "the previous run, check both the original function and "
                "subtract. Run the checks and report their results."
            ),
        })

        # Second run: resume the workspace and add subtraction.
        session = await client.resume(state)
        async with session:
            second_result = await Runner.run(
                agent,
                conversation,
                max_turns=20,
                hooks=ShellLogger(),
                run_config=RunConfig(sandbox=SandboxRunConfig(session=session)),
            )
        print(second_result.final_output)
    finally:
        await client.delete(session)


if __name__ == "__main__":
    asyncio.run(main())
