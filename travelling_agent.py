from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv

load_dotenv()

def build_agent():
    return Agent(
        model=Groq(id="llama-3.3-70b-versatile"),
        tools=[DuckDuckGoTools()],
        markdown=True,
        instructions="You are a helpful travel expert.",
        add_datetime_to_context=True,
    )

groq_agent = build_agent()
groq_agent.print_response("is travelling good today to UAE?")
