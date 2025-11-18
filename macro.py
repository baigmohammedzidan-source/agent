from google.adk.agents.llm_agent import Agent
from google.adk.models.google_llm import Gemini
from google.adk.tools import google_search
from google.genai import types

retry_config=types.HttpRetryOptions(
    attempts=5,  # Maximum retry attempts
    exp_base=7,  # Delay multiplier
    initial_delay=1, # Initial delay before first retry (in seconds)
    http_status_codes=[429, 500, 503, 504] # Retry on these HTTP errors
)

Micro_agent= Agent(
    name="Micro",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    description="A simple agent that can analyze data and gives and answer for the next minute.",
    instruction="You are a expert business analist,Your task is to go throught the data using google_search tool and give your opinon in yes or no(This is for few upcoming minutes this should be less than day),Give answer in short and structured manner preferabily in less than 30 words,Use bullit points wherever possible",
    tools=[google_search],
)
