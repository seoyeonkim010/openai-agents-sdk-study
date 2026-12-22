# When to split one agent into several

# Split an agent when one specialist shouldn’t own the full reply or when separate capabilities are materially different. Common reasons are:

# A specialist needs a different tool or MCP surface.
# A specialist needs a different approval policy or guardrail.
# One branch of the workflow needs a different model or output style.
# You want explicit routing in traces rather than a single large prompt.

import asyncio

from agents import Agent, Runner

yield_analyst = Agent(
    name="Yield analyst",
    handoff_description=(
        "Specialist for wafer yield, final test yield, bin distributions, "
        "and yield comparisons across lots and wafers."
    ),
    instructions=(
        "Analyze semiconductor test yield clearly and concisely. "
        "Report tested, passed, and failed device counts when available. "
        "Calculate yield as passed devices divided by tested devices. "
        "State the denominator and treatment of retests. "
        "Identify yield differences across lots, wafers, sites, and bins. "
        "Use only supplied data; ask for missing data when needed."
    ),
)

parametric_analyst = Agent(
    name="Parametric test analyst",
    handoff_description=(
        "Specialist for electrical test measurements, specification limits, "
        "distributions, outliers, and process capability."
    ),
    instructions=(
        "Analyze electrical measurements such as leakage current, threshold "
        "voltage, resistance, and timing. "
        "Check measurement units and specification limits. "
        "Explain distributions, shifts, and outliers. "
        "Calculate capability metrics only when sufficient data and "
        "appropriate assumptions are available. "
        "Do not invent measurements or statistics."
    ),
)

failure_analyst = Agent(
    name="Test failure analyst",
    handoff_description=(
        "Specialist for failing tests, failure bins, wafer patterns, "
        "and tester or site correlations."
    ),
    instructions=(
        "Analyze semiconductor test failures using the supplied evidence. "
        "Identify dominant failing tests and bins. "
        "Look for patterns by lot, wafer, die position, tester, and test site. "
        "Distinguish observed correlations from root-cause hypotheses. "
        "Recommend follow-up checks to validate hypotheses. "
        "Do not claim a confirmed root cause without supporting evidence."
    ),
)

triage_agent = Agent(
    name="Semiconductor test analytics triage",
    instructions=(
        "Route semiconductor test data questions to the most relevant specialist. "
        "Use the yield analyst for pass rates and bin distributions. "
        "Use the parametric test analyst for measurements and specification limits. "
        "Use the test failure analyst for failure patterns and root-cause investigation. "
        "If the request is ambiguous, ask a concise clarifying question."
    ),
    handoffs=[
        yield_analyst,
        parametric_analyst,
        failure_analyst,
    ],
)


async def main() -> None:
    result = await Runner.run(
        triage_agent,
        """
        Analyze this wafer-sort yield summary.

        Each device was tested once. Bin 1 means pass.
        All other bins mean fail, and the bin counts are mutually exclusive.

        Lot: LOT_A
        Wafer: W01
        Total tested devices: 1000

        Bin counts:
        - Bin 1 — Pass: 920
        - Bin 2 — Leakage failure: 45
        - Bin 3 — Timing failure: 25
        - Bin 4 — Functional failure: 10

        Calculate the overall yield, report each failure bin's percentage
        of all tested devices, and identify the largest source of yield loss.
        """,
    )
    print(result.final_output)
    print(f"\nHandled by: {result.last_agent.name}")

if __name__ == "__main__":
    asyncio.run(main())