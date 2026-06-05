from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team
from dotenv import load_dotenv

load_dotenv()

eng_agent = Agent(
    name="English Agent",
    role="You answer questions in English"
)

chinese_agent = Agent(
    name="Chinese Agent",
    role="You answer questions in Chinese"
)

hindi_agent = Agent(
    name="Hindi Agent",
    role="You answer questions in Hindi"
)

team_leader = Team(
    name="Answer & Translation Team",
    members=[
        eng_agent,
        hindi_agent,
        chinese_agent
    ],
    model=Groq(id="qwen/qwen3-32b"),
    markdown=True,
    show_members_responses=True,
    instructions="""all member agents must respond to answer  to specific query in their specific language.
      Do not route just one agent
      output the response of all language
      """
)

team_leader.print_response("WHAT IS THE CAPITAL OF INDIA")