import os
import chainlit as cl
from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


@cl.on_chat_start
async def start():
    cl.user_session.set("history", [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Remember information from the current conversation."
        }
    ])

    await cl.Message(
        content="🤖 Hello! I am your AI Assistant. How can I help you?"
    ).send()


@cl.on_message
async def main(message: cl.Message):

    history = cl.user_session.get("history")

    history.append({
        "role": "user",
        "content": message.content
    })

    response = await client.chat.completions.create(
        model="gemini-3.6-flash",
        messages=history
    )

    answer = response.choices[0].message.content

    history.append({
        "role": "assistant",
        "content": answer
    })

    cl.user_session.set("history", history)

    await cl.Message(content=answer).send()