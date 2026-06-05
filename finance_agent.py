from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

load_dotenv()

def build_agent():
    return Agent(
        model=Groq(id="llama-3.3-70b-versatile"),
        tools=[YFinanceTools()],
        markdown=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["Use given tools whenever possible Format your response using markdown and use tables to display data where possible."],
        debug_mode=True,
    )

groq_agent = build_agent()
groq_agent.print_response("share NVDA stock prices in INR and give analyst recommedations", markdown=True)