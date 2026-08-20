import os
import chainlit as cl

from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel
from openai import AsyncOpenAI

from tool import get_weather

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")

client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-3.6-flash",
    openai_client=client
)

agent = Agent(
    name="Weather Assistant",
    instructions=(
        "You are a helpful weather assistant. "
        "When the user asks about weather, use the get_weather tool."
    ),
    model=model,
    tools=[get_weather]
)


@cl.on_chat_start
async def start():
    await cl.Message(
        content="🌤️ Hello! I am your Weather Assistant. "
                "Ask me about the weather in Karachi, Lahore, Islamabad or Peshawar."
    ).send()


@cl.on_message
async def main(message: cl.Message):

    result = await Runner.run(
        agent,
        message.content
    )

    await cl.Message(
        content=result.final_output
    ).send()