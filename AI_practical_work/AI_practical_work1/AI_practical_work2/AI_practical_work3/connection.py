import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import OpenAIProvider, RunConfig

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIProvider(
    openai_client=external_client
)

config = RunConfig(
    model="gemini-2.0-flash",
    model_provider=model,
    tracing_disabled=True
)