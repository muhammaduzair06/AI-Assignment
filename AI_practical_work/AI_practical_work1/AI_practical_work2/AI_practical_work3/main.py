from agents import Agent, Runner, handoff
import asyncio
from connection import config


billing_agent = Agent(
    name="Billing Agent",
    instructions="You only answer questions related to billing."
)

refund_agent = Agent(
    name="Refund Agent",
    instructions="You handle refund-related requests."
)

refund_handoff = handoff(
    agent=refund_agent,
    tool_name_override="refund_tool",
    tool_description_override="Handle refund requests."
)

triage_agent = Agent(
    name="Triage Agent",
    instructions="Read the user's request and send it to the correct agent.",
    handoffs=[
        billing_agent,
        refund_handoff
    ]
)


async def main():
    result = await Runner.run(
        triage_agent,
        "I want a refund for my recent purchase.",
        run_config=config
    )

    print(result.final_output)


if __name__ == "_main_":
    asyncio.run(main())