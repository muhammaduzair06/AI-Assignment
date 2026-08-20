import chainlit as cl

@cl.on_chat_start
async def start():
    await cl.Message(
        content="🤖 Hello! I am your AI Assistant. Ask me anything."
    ).send()

@cl.on_message
async def chatbot(message: cl.Message):

    user = message.content.lower()

    if "hi" in user or "hello" in user:
        reply = "Hello! How can I help you today? 😊"

    elif "name" in user:
        reply = "I am a simple AI chatbot created using Chainlit."

    elif "how are you" in user:
        reply = "I'm doing great! Thanks for asking."

    elif "bye" in user:
        reply = "Goodbye! Have a nice day. 👋"

    else:
        reply = f"Sorry, I don't understand: {message.content}"

    await cl.Message(content=reply).send()